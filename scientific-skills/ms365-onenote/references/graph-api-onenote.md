# Microsoft Graph API — OneNote Endpoints Reference

## Base URL

```
https://graph.microsoft.com/v1.0
```

## Notebook Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List notebooks | GET | `/me/onenote/notebooks` |
| Get notebook | GET | `/me/onenote/notebooks/{id}` |
| Create notebook | POST | `/me/onenote/notebooks` |
| List sections | GET | `/me/onenote/notebooks/{id}/sections` |
| List section groups | GET | `/me/onenote/notebooks/{id}/sectionGroups` |

## Section Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List all sections | GET | `/me/onenote/sections` |
| Get section | GET | `/me/onenote/sections/{id}` |
| Create section | POST | `/me/onenote/notebooks/{id}/sections` |

## Page Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List pages | GET | `/me/onenote/sections/{id}/pages` |
| List all pages | GET | `/me/onenote/pages` |
| Get page metadata | GET | `/me/onenote/pages/{id}` |
| Get page content | GET | `/me/onenote/pages/{id}/content` |
| Create page | POST | `/me/onenote/sections/{id}/pages` |
| Update page | PATCH | `/me/onenote/pages/{id}/content` |
| Delete page | DELETE | `/me/onenote/pages/{id}` |
| Copy page | POST | `/me/onenote/pages/{id}/copyToSection` |

## Search

```
GET /me/onenote/pages?$search=search terms&$select=title,createdDateTime
```

## Creating Pages

Pages are created by sending HTML in the request body:

```
POST /me/onenote/sections/{sectionId}/pages
Content-Type: text/html

<!DOCTYPE html>
<html>
<head><title>Page Title</title></head>
<body>
    <p>Page content here</p>
</body>
</html>
```

## Updating Pages (PATCH)

Updates use JSON with target-action pairs:

```json
[
    {
        "target": "body",
        "action": "append",
        "content": "<p>New content appended</p>"
    }
]
```

### Actions

| Action | Description |
|--------|-------------|
| `append` | Add content after the target |
| `prepend` | Add content before the target |
| `replace` | Replace the target content |
| `insert` | Insert after specified position |

## Permissions

| Permission | Type | Description |
|------------|------|-------------|
| Notes.Read | Delegated | Read user OneNote notebooks |
| Notes.ReadWrite | Delegated | Read and write notebooks |
| Notes.Read.All | Delegated | Read all notebooks user can access |
| Notes.Create | Delegated | Create new notebooks |
| Notes.ReadWrite.All | Application | Full OneNote access |
