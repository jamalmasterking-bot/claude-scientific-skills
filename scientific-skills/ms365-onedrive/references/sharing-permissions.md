# OneDrive Sharing & Permissions Guide

## Creating Sharing Links

### View-Only Link (Organization)

```json
POST /me/drive/items/{id}/createLink
{
    "type": "view",
    "scope": "organization"
}
```

### Edit Link (Anyone)

```json
{
    "type": "edit",
    "scope": "anonymous",
    "expirationDateTime": "2026-04-15T00:00:00Z",
    "password": "optional-password"
}
```

## Link Types

| Type | Description |
|------|-------------|
| `view` | Read-only access |
| `edit` | Read-write access |
| `embed` | Embeddable preview |

## Link Scopes

| Scope | Description |
|-------|-------------|
| `anonymous` | Anyone with the link (no sign-in required) |
| `organization` | Anyone in the organization |
| `users` | Specific people only |

## Inviting Specific Users

```json
POST /me/drive/items/{id}/invite
{
    "recipients": [
        {"email": "user@example.com"}
    ],
    "roles": ["write"],
    "requireSignIn": true,
    "sendInvitation": true,
    "message": "Please review this document."
}
```

## Roles

| Role | Description |
|------|-------------|
| `read` | View only |
| `write` | View and edit |
| `owner` | Full control |

## Managing Permissions

```
GET /me/drive/items/{id}/permissions         # List all permissions
DELETE /me/drive/items/{id}/permissions/{id}  # Remove specific access
PATCH /me/drive/items/{id}/permissions/{id}   # Update role
```
