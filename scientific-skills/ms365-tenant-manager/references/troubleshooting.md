# M365 Tenant Manager — Troubleshooting Guide

## Common Issues

### "Insufficient privileges" Error

**Cause:** The signed-in account lacks required admin roles.

**Fix:**
```powershell
# Check current roles
Get-MgDirectoryRoleMember -DirectoryRoleId (Get-MgDirectoryRole -Filter "displayName eq 'Global Administrator'").Id |
    Select-Object AdditionalProperties
```

Ensure the account has the appropriate role (Global Admin, User Admin, etc.).

### Microsoft.Graph Module Not Found

**Fix:**
```powershell
# Install the module
Install-Module Microsoft.Graph -Scope CurrentUser -Force

# If already installed, update
Update-Module Microsoft.Graph

# Import specific submodules as needed
Import-Module Microsoft.Graph.Users
Import-Module Microsoft.Graph.Identity.DirectoryManagement
```

### "Connect-MgGraph: InteractiveBrowserCredential authentication failed"

**Cause:** Browser popup blocked or auth flow interrupted.

**Fix:**
```powershell
# Use device code flow instead
Connect-MgGraph -Scopes "Directory.Read.All" -UseDeviceCode
```

### Bulk Operations Throttled (429 Too Many Requests)

**Fix:** Add delays between operations:
```powershell
Import-Csv .\users.csv | ForEach-Object {
    # ... operation ...
    Start-Sleep -Milliseconds 500  # 500ms delay between requests
}
```

### DNS Propagation Delay

**Symptom:** Domain verification fails after adding DNS records.

**Fix:** Wait up to 48 hours. Check propagation:
```bash
nslookup -type=TXT yourdomain.com
nslookup -type=MX yourdomain.com
dig TXT yourdomain.com
```

### Conditional Access Policy Not Working

**Checklist:**
1. Is the policy state `enabled` (not `enabledForReportingButNotEnforced`)?
2. Are the conditions correct (users, apps, client types)?
3. Check Sign-in logs for the specific user/event
4. Verify no conflicting policies with higher priority

### ExchangeOnlineManagement Module Errors

```powershell
# Install/update
Install-Module ExchangeOnlineManagement -Scope CurrentUser -Force

# Connect
Connect-ExchangeOnline -UserPrincipalName admin@contoso.com

# If certificate-based:
Connect-ExchangeOnline -AppId <app-id> -CertificateThumbprint <thumbprint> -Organization contoso.onmicrosoft.com
```

### License Assignment Fails

**Common causes:**
- No available licenses (all consumed)
- Conflicting service plans
- User location not set

```powershell
# Check available licenses
Get-MgSubscribedSku | Select-Object SkuPartNumber, ConsumedUnits, @{N="Available";E={$_.PrepaidUnits.Enabled - $_.ConsumedUnits}}

# Set user location (required for license assignment)
Update-MgUser -UserId $userId -UsageLocation "US"
```
