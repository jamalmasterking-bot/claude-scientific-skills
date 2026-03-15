# Microsoft Graph API — OneDrive Endpoints Reference

## Base URL

```
https://graph.microsoft.com/v1.0
```

## Drive Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| Get my drive | GET | `/me/drive` |
| Get drive root | GET | `/me/drive/root` |
| List root children | GET | `/me/drive/root/children` |
| List folder children | GET | `/me/drive/root:/{path}:/children` |
| Get item by ID | GET | `/me/drive/items/{id}` |
| Get item by path | GET | `/me/drive/root:/{path}` |

## File Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| Upload small file | PUT | `/me/drive/root:/{filename}:/content` |
| Create upload session | POST | `/me/drive/root:/{filename}:/createUploadSession` |
| Download file | GET | `/me/drive/items/{id}/content` |
| Delete item | DELETE | `/me/drive/items/{id}` |
| Move/rename | PATCH | `/me/drive/items/{id}` |
| Copy item | POST | `/me/drive/items/{id}/copy` |

## Folder Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| Create folder | POST | `/me/drive/root/children` |
| Create subfolder | POST | `/me/drive/items/{parentId}/children` |

## Search & Special Folders

| Operation | Method | Endpoint |
|-----------|--------|----------|
| Search | GET | `/me/drive/root/search(q='{query}')` |
| Recent files | GET | `/me/drive/recent` |
| Shared with me | GET | `/me/drive/sharedWithMe` |

## Sharing

| Operation | Method | Endpoint |
|-----------|--------|----------|
| Create sharing link | POST | `/me/drive/items/{id}/createLink` |
| List permissions | GET | `/me/drive/items/{id}/permissions` |
| Grant access | POST | `/me/drive/items/{id}/invite` |
| Remove access | DELETE | `/me/drive/items/{id}/permissions/{id}` |

## Versioning

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List versions | GET | `/me/drive/items/{id}/versions` |
| Get version | GET | `/me/drive/items/{id}/versions/{id}` |
| Restore version | POST | `/me/drive/items/{id}/versions/{id}/restoreVersion` |

## Delta (Change Tracking)

```
GET /me/drive/root/delta
```

Returns changes since last sync. Use the `@odata.deltaLink` from the response for subsequent calls.

## Permissions

| Permission | Type | Description |
|------------|------|-------------|
| Files.Read | Delegated | Read user's files |
| Files.ReadWrite | Delegated | Read and write user's files |
| Files.Read.All | Delegated | Read all files user can access |
| Files.ReadWrite.All | Delegated/Application | Full file access |
