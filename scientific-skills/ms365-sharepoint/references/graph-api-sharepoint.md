# Microsoft Graph API — SharePoint Endpoints Reference

## Base URL

```
https://graph.microsoft.com/v1.0
```

## Site Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| Search sites | GET | `/sites?search={query}` |
| Get root site | GET | `/sites/root` |
| Get site by ID | GET | `/sites/{id}` |
| Get site by path | GET | `/sites/{hostname}:/sites/{path}` |
| List subsites | GET | `/sites/{id}/sites` |

## Drive (Document Library) Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List drives | GET | `/sites/{id}/drives` |
| Get default drive | GET | `/sites/{id}/drive` |
| List items in root | GET | `/drives/{id}/root/children` |
| List items by path | GET | `/drives/{id}/root:/{path}:/children` |
| Get item | GET | `/drives/{id}/items/{id}` |
| Upload file (<4 MB) | PUT | `/drives/{id}/root:/{filename}:/content` |
| Create upload session | POST | `/drives/{id}/root:/{filename}:/createUploadSession` |
| Download file | GET | `/drives/{id}/items/{id}/content` |
| Delete item | DELETE | `/drives/{id}/items/{id}` |
| Move/rename item | PATCH | `/drives/{id}/items/{id}` |
| Create folder | POST | `/drives/{id}/root/children` |

## List Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List all lists | GET | `/sites/{id}/lists` |
| Get list | GET | `/sites/{id}/lists/{id}` |
| Create list | POST | `/sites/{id}/lists` |
| List items | GET | `/sites/{id}/lists/{id}/items` |
| Get item | GET | `/sites/{id}/lists/{id}/items/{id}` |
| Create item | POST | `/sites/{id}/lists/{id}/items` |
| Update item | PATCH | `/sites/{id}/lists/{id}/items/{id}/fields` |
| Delete item | DELETE | `/sites/{id}/lists/{id}/items/{id}` |
| List columns | GET | `/sites/{id}/lists/{id}/columns` |
| Create column | POST | `/sites/{id}/lists/{id}/columns` |

## Search

```json
POST /search/query
{
    "requests": [{
        "entityTypes": ["driveItem", "listItem", "site"],
        "query": {"queryString": "search terms"}
    }]
}
```

## Permissions

| Permission | Type | Description |
|------------|------|-------------|
| Sites.Read.All | Delegated/Application | Read all site collections |
| Sites.ReadWrite.All | Delegated/Application | Read and write all sites |
| Sites.Manage.All | Delegated | Create, edit, and delete sites |
| Files.ReadWrite.All | Delegated | Access files across sites |
