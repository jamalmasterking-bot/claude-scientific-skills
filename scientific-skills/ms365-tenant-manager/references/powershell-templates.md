# PowerShell Templates for M365 Tenant Administration

## Connection Template

```powershell
# Connect with required scopes
Connect-MgGraph -Scopes @(
    "Directory.Read.All",
    "Directory.ReadWrite.All",
    "Policy.Read.All",
    "Policy.ReadWrite.ConditionalAccess",
    "AuditLog.Read.All",
    "Reports.Read.All",
    "User.ReadWrite.All"
)
```

## Bulk User Provisioning

```powershell
# CSV format: DisplayName,UserPrincipalName,Department,JobTitle,LicenseSku
$licenseSku = (Get-MgSubscribedSku | Where-Object { $_.SkuPartNumber -eq "ENTERPRISEPACK" }).SkuId

Import-Csv .\users.csv | ForEach-Object {
    try {
        $password = (New-Guid).ToString().Substring(0,12) + "!Aa1"
        $user = New-MgUser `
            -DisplayName $_.DisplayName `
            -UserPrincipalName $_.UserPrincipalName `
            -Department $_.Department `
            -JobTitle $_.JobTitle `
            -AccountEnabled `
            -PasswordProfile @{
                Password = $password
                ForceChangePasswordNextSignIn = $true
            }

        Set-MgUserLicense -UserId $user.Id `
            -AddLicenses @(@{ SkuId = $licenseSku }) `
            -RemoveLicenses @()

        [PSCustomObject]@{
            UPN = $_.UserPrincipalName
            Status = "Success"
            TempPassword = $password
        }
    } catch {
        [PSCustomObject]@{
            UPN = $_.UserPrincipalName
            Status = "Failed: $_"
            TempPassword = ""
        }
    }
} | Export-Csv .\provisioning_results.csv -NoTypeInformation
```

## License Inventory Report

```powershell
Get-MgSubscribedSku | ForEach-Object {
    [PSCustomObject]@{
        SKU = $_.SkuPartNumber
        Total = $_.PrepaidUnits.Enabled
        Consumed = $_.ConsumedUnits
        Available = $_.PrepaidUnits.Enabled - $_.ConsumedUnits
    }
} | Format-Table -AutoSize
```

## Conditional Access — Block Legacy Auth

```powershell
$policy = @{
    DisplayName = "Block Legacy Authentication"
    State = "enabled"
    Conditions = @{
        ClientAppTypes = @("exchangeActiveSync", "other")
        Users = @{ IncludeUsers = @("All") }
    }
    GrantControls = @{
        Operator = "OR"
        BuiltInControls = @("block")
    }
}
New-MgIdentityConditionalAccessPolicy -BodyParameter $policy
```

## Conditional Access — Require MFA

```powershell
$policy = @{
    DisplayName = "Require MFA for All Users"
    State = "enabledForReportingButNotEnforced"
    Conditions = @{
        Users = @{ IncludeUsers = @("All") }
        Applications = @{ IncludeApplications = @("All") }
    }
    GrantControls = @{
        Operator = "OR"
        BuiltInControls = @("mfa")
    }
}
New-MgIdentityConditionalAccessPolicy -BodyParameter $policy
```

## User Offboarding

```powershell
function Invoke-UserOffboarding {
    param([string]$UserPrincipalName)

    $user = Get-MgUser -Filter "userPrincipalName eq '$UserPrincipalName'"
    if (-not $user) { Write-Error "User not found"; return }

    # 1. Block sign-in
    Update-MgUser -UserId $user.Id -AccountEnabled:$false

    # 2. Revoke sessions
    Invoke-MgInvalidateAllUserRefreshToken -UserId $user.Id

    # 3. Remove licenses
    $licenses = (Get-MgUserLicenseDetail -UserId $user.Id).SkuId
    if ($licenses) {
        Set-MgUserLicense -UserId $user.Id -AddLicenses @() -RemoveLicenses $licenses
    }

    # 4. Convert mailbox to shared
    Set-Mailbox -Identity $UserPrincipalName -Type Shared

    # 5. Remove from groups
    Get-MgUserMemberOf -UserId $user.Id | ForEach-Object {
        try { Remove-MgGroupMemberByRef -GroupId $_.Id -DirectoryObjectId $user.Id } catch {}
    }

    Write-Host "Offboarding complete for $UserPrincipalName"
}
```
