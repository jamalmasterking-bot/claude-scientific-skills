# Microsoft Graph API — Mail Endpoints Reference

## Base URL

```
https://graph.microsoft.com/v1.0
```

## Message Operations

| Operation | Method | Endpoint | Notes |
|-----------|--------|----------|-------|
| List messages | GET | `/me/messages` | Supports `$filter`, `$select`, `$orderby`, `$top`, `$skip` |
| Get message | GET | `/me/messages/{id}` | Returns full message with body |
| Send mail | POST | `/me/sendMail` | Sends and optionally saves to Sent Items |
| Create draft | POST | `/me/messages` | Creates a draft message |
| Update message | PATCH | `/me/messages/{id}` | Update properties like `isRead`, `flag` |
| Delete message | DELETE | `/me/messages/{id}` | Moves to Deleted Items |
| Reply | POST | `/me/messages/{id}/reply` | Reply to sender |
| Reply all | POST | `/me/messages/{id}/replyAll` | Reply to all recipients |
| Forward | POST | `/me/messages/{id}/forward` | Forward to new recipients |
| Move message | POST | `/me/messages/{id}/move` | Move to a different folder |
| Copy message | POST | `/me/messages/{id}/copy` | Copy to a different folder |

## Folder Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List folders | GET | `/me/mailFolders` |
| Get folder | GET | `/me/mailFolders/{id}` |
| Create folder | POST | `/me/mailFolders` |
| Update folder | PATCH | `/me/mailFolders/{id}` |
| Delete folder | DELETE | `/me/mailFolders/{id}` |
| List messages in folder | GET | `/me/mailFolders/{id}/messages` |

## Well-Known Folder Names

Use these instead of IDs: `inbox`, `drafts`, `sentitems`, `deleteditems`, `archive`, `junkemail`.

```
GET /me/mailFolders/inbox/messages
```

## Attachment Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List attachments | GET | `/me/messages/{id}/attachments` |
| Get attachment | GET | `/me/messages/{id}/attachments/{id}` |
| Add attachment | POST | `/me/messages/{id}/attachments` |

## Mail Rules

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List rules | GET | `/me/mailFolders/inbox/messageRules` |
| Create rule | POST | `/me/mailFolders/inbox/messageRules` |
| Update rule | PATCH | `/me/mailFolders/inbox/messageRules/{id}` |
| Delete rule | DELETE | `/me/mailFolders/inbox/messageRules/{id}` |

## Common Query Parameters

- `$select` — Choose specific fields: `?$select=subject,from,receivedDateTime`
- `$filter` — Filter results: `?$filter=isRead eq false`
- `$orderby` — Sort: `?$orderby=receivedDateTime desc`
- `$top` — Limit results: `?$top=25`
- `$search` — Full-text search: `?$search="quarterly report"`
- `$count` — Include count: `?$count=true`

## Permissions Reference

| Permission | Type | Description |
|------------|------|-------------|
| Mail.Read | Delegated | Read user mail |
| Mail.ReadWrite | Delegated | Read and write user mail |
| Mail.Send | Delegated | Send mail as user |
| Mail.Read | Application | Read mail in all mailboxes |
| Mail.ReadWrite | Application | Read and write mail in all mailboxes |
| Mail.Send | Application | Send mail as any user |
