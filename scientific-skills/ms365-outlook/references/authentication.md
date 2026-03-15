# Microsoft Graph API — Authentication Guide

## Overview

Microsoft Graph uses OAuth 2.0 for authentication. There are two main flows:

1. **Delegated (user context)** — User signs in and grants permissions
2. **Application (app-only)** — App authenticates without a user

## Azure App Registration Setup

1. Go to [Azure Portal](https://portal.azure.com) > Microsoft Entra ID > App registrations
2. Click "New registration"
3. Set a name and redirect URI (`http://localhost` for dev)
4. Note the **Application (client) ID** and **Directory (tenant) ID**
5. Under "Certificates & secrets", create a new client secret
6. Under "API permissions", add Microsoft Graph permissions

## Authentication with MSAL (Python)

### Delegated Flow (Device Code)

```python
import msal

app = msal.PublicClientApplication(
    client_id=CLIENT_ID,
    authority=f"https://login.microsoftonline.com/{TENANT_ID}"
)

flow = app.initiate_device_flow(scopes=["Mail.ReadWrite", "Mail.Send"])
print(flow["message"])  # User visits URL and enters code

result = app.acquire_token_by_device_flow(flow)
access_token = result["access_token"]
```

### Application Flow (Client Credentials)

```python
import msal

app = msal.ConfidentialClientApplication(
    client_id=CLIENT_ID,
    client_credential=CLIENT_SECRET,
    authority=f"https://login.microsoftonline.com/{TENANT_ID}"
)

result = app.acquire_token_for_client(
    scopes=["https://graph.microsoft.com/.default"]
)
access_token = result["access_token"]
```

## Token Management

- Access tokens expire after **~1 hour**
- Use `acquire_token_silent()` to get cached tokens before requesting new ones
- MSAL handles token caching and refresh automatically when configured

```python
accounts = app.get_accounts()
if accounts:
    result = app.acquire_token_silent(scopes, account=accounts[0])
    if not result:
        result = app.acquire_token_for_client(scopes=["https://graph.microsoft.com/.default"])
```

## Environment Variables

```bash
export MS365_TENANT_ID="your-directory-tenant-id"
export MS365_CLIENT_ID="your-application-client-id"
export MS365_CLIENT_SECRET="your-client-secret-value"
```

## Using the Access Token

```python
import requests

headers = {
    "Authorization": f"Bearer {access_token}",
    "Content-Type": "application/json"
}

response = requests.get(
    "https://graph.microsoft.com/v1.0/me",
    headers=headers
)
```
