# Microsoft 365 Security Policies Guide

## Conditional Access Policies

### Policy States

| State | Behavior |
|-------|----------|
| `enabled` | Policy is enforced |
| `disabled` | Policy is off |
| `enabledForReportingButNotEnforced` | Report-only mode (recommended for testing) |

### Common Policy Patterns

1. **Require MFA for admins** — Target admin roles with MFA grant control
2. **Block legacy auth** — Block `exchangeActiveSync` and `other` client types
3. **Require compliant device** — Grant access only from compliant/domain-joined devices
4. **Block risky sign-ins** — Condition on sign-in risk level (requires AAD P2)
5. **Named locations** — Allow/block based on IP ranges or countries

### Deployment Best Practice

1. Create policy in **report-only** mode
2. Monitor Sign-in logs for 48-72 hours
3. Review impact in Conditional Access insights
4. Switch to **enabled** when satisfied

## MFA Enforcement

### Per-User MFA (Legacy)

```powershell
# Not recommended — use Conditional Access instead
```

### Security Defaults

Enable for tenants without Conditional Access:

```powershell
$body = @{ isEnabled = $true }
Invoke-MgGraphRequest -Method PATCH `
    -Uri "https://graph.microsoft.com/v1.0/policies/identitySecurityDefaultsEnforcementPolicy" `
    -Body ($body | ConvertTo-Json)
```

## Data Loss Prevention (DLP)

DLP policies are configured in the Microsoft Purview compliance portal:
- Protect sensitive information (credit cards, SSNs, etc.)
- Apply to Exchange, SharePoint, OneDrive, Teams
- Configure actions: block, notify, encrypt

## Retention Policies

Configure in Microsoft Purview:
- **Retain** content for a specified period
- **Delete** content after a specified period
- Apply to Exchange, SharePoint, OneDrive, Teams, Yammer

## Audit Logging

```powershell
# Enable unified audit log
Set-AdminAuditLogConfig -UnifiedAuditLogIngestionEnabled $true

# Search audit logs
Search-UnifiedAuditLog -StartDate (Get-Date).AddDays(-7) -EndDate (Get-Date) `
    -Operations "UserLoggedIn","FileAccessed" -ResultSize 100
```

## Microsoft Secure Score

```powershell
# Check current score
Get-MgSecuritySecureScore -Top 1 | Select-Object CurrentScore, MaxScore

# List improvement actions
Get-MgSecuritySecureScoreControlProfile |
    Where-Object { $_.ImplementationStatus -ne "implemented" } |
    Sort-Object MaxScore -Descending |
    Select-Object Title, MaxScore, ImplementationStatus -First 10
```
