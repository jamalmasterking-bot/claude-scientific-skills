---
name: ms365-sharepoint
description: "Use this skill when the user wants to interact with SharePoint Online via Microsoft Graph API. Triggers include: any mention of 'sharepoint', 'sharepoint site', 'sharepoint list', 'document library', 'sharepoint page', or requests to access, upload, or manage documents on SharePoint. Also use for creating sites, managing lists, permissions, and site content. Do NOT use for personal file storage (use ms365-onedrive) or email (use ms365-outlook)."
license: MIT
metadata:
    skill-author: K-Dense Inc.
    source: Adapted from Microsoft Graph API SharePoint documentation and openclaw/skills
---

# Microsoft 365 SharePoint — Sites, Lists & Document Libraries

Access SharePoint sites, manage document libraries, work with lists, and automate site operations via the Microsoft Graph API.

---

## When to Use This Skill

- User asks about SharePoint sites, lists, or document libraries
- User mentions "sharepoint", "document library", or "sharepoint site"
- User wants to upload or download files from SharePoint
- User needs to create or manage SharePoint lists
- User wants to search across SharePoint content
- User needs to manage site permissions or settings

---

## Core Capabilities

1. **Sites** — List, search, and access SharePoint sites and subsites
2. **Document Libraries** — Browse, upload, download, and manage files
3. **Lists** — Create, read, update, and delete list items
4. **Search** — Full-text search across SharePoint content
5. **Permissions** — Manage sharing and access permissions
6. **Pages** — Access and manage modern SharePoint pages
7. **Columns & Content Types** — Define and manage list/library schemas

---

## Prerequisites

### Azure App Registration

Add these API permissions:
- `Sites.Read.All` — Read SharePoint sites
- `Sites.ReadWrite.All` — Read and write SharePoint sites
- `Files.ReadWrite.All` — Access files across SharePoint and OneDrive

### Authentication

```bash
export MS365_TENANT_ID="your-tenant-id"
export MS365_CLIENT_ID="your-client-id"
export MS365_CLIENT_SECRET="your-client-secret"
```

### Python Dependencies

```bash
pip install msal requests
```

---

## Quick Start

### List SharePoint Sites

```python
response = requests.get(
    "https://graph.microsoft.com/v1.0/sites?search=*",
    headers=headers
)
sites = response.json().get("value", [])
for site in sites:
    print(f"{site['displayName']} — {site['webUrl']}")
```

### Get a Specific Site

```python
# By hostname and path
response = requests.get(
    "https://graph.microsoft.com/v1.0/sites/contoso.sharepoint.com:/sites/ProjectAlpha",
    headers=headers
)
site = response.json()
print(f"Site: {site['displayName']} (ID: {site['id']})")
```

### List Document Libraries

```python
site_id = "your-site-id"
response = requests.get(
    f"https://graph.microsoft.com/v1.0/sites/{site_id}/drives",
    headers=headers
)
drives = response.json().get("value", [])
for drive in drives:
    print(f"{drive['name']} — {drive['webUrl']}")
```

### Browse Files in a Library

```python
drive_id = "your-drive-id"
response = requests.get(
    f"https://graph.microsoft.com/v1.0/drives/{drive_id}/root/children",
    headers=headers
)
items = response.json().get("value", [])
for item in items:
    item_type = "Folder" if "folder" in item else "File"
    print(f"[{item_type}] {item['name']}")
```

### Upload a File to SharePoint

```python
drive_id = "your-drive-id"
file_name = "report.pdf"

with open(file_name, "rb") as f:
    response = requests.put(
        f"https://graph.microsoft.com/v1.0/drives/{drive_id}/root:/{file_name}:/content",
        headers={**headers, "Content-Type": "application/octet-stream"},
        data=f
    )
print(f"Uploaded: {response.json()['name']} ({response.json()['size']} bytes)")
```

### Download a File

```python
item_id = "your-item-id"
drive_id = "your-drive-id"

response = requests.get(
    f"https://graph.microsoft.com/v1.0/drives/{drive_id}/items/{item_id}/content",
    headers=headers,
    allow_redirects=True
)
with open("downloaded_file.pdf", "wb") as f:
    f.write(response.content)
```

---

## Workflows

### Workflow 1: SharePoint List Operations

```python
site_id = "your-site-id"

# Create a new list
new_list = {
    "displayName": "Project Tasks",
    "columns": [
        {"name": "TaskName", "text": {}},
        {"name": "Status", "choice": {"choices": ["Not Started", "In Progress", "Done"]}},
        {"name": "DueDate", "dateTime": {}},
        {"name": "Assignee", "personOrGroup": {}}
    ],
    "list": {"template": "genericList"}
}

response = requests.post(
    f"https://graph.microsoft.com/v1.0/sites/{site_id}/lists",
    headers={**headers, "Content-Type": "application/json"},
    json=new_list
)
list_id = response.json()["id"]

# Add items to the list
new_item = {
    "fields": {
        "TaskName": "Review documentation",
        "Status": "In Progress",
        "DueDate": "2026-03-25"
    }
}

requests.post(
    f"https://graph.microsoft.com/v1.0/sites/{site_id}/lists/{list_id}/items",
    headers={**headers, "Content-Type": "application/json"},
    json=new_item
)
```

### Workflow 2: Search SharePoint Content

```python
search_body = {
    "requests": [{
        "entityTypes": ["driveItem", "listItem", "site"],
        "query": {"queryString": "quarterly report 2026"},
        "from": 0,
        "size": 25
    }]
}

response = requests.post(
    "https://graph.microsoft.com/v1.0/search/query",
    headers={**headers, "Content-Type": "application/json"},
    json=search_body
)

hits = response.json()["value"][0]["hitsContainers"][0].get("hits", [])
for hit in hits:
    resource = hit["resource"]
    print(f"{resource.get('name', 'N/A')} — {resource.get('webUrl', '')}")
```

### Workflow 3: Large File Upload (>4 MB)

```python
import os

file_path = "large_dataset.csv"
file_size = os.path.getsize(file_path)

# Create upload session
upload_session = requests.post(
    f"https://graph.microsoft.com/v1.0/drives/{drive_id}/root:/{os.path.basename(file_path)}:/createUploadSession",
    headers={**headers, "Content-Type": "application/json"},
    json={"item": {"@microsoft.graph.conflictBehavior": "rename"}}
).json()

upload_url = upload_session["uploadUrl"]

# Upload in 10 MB chunks
chunk_size = 10 * 1024 * 1024
with open(file_path, "rb") as f:
    chunk_start = 0
    while chunk_start < file_size:
        chunk_end = min(chunk_start + chunk_size, file_size) - 1
        chunk_data = f.read(chunk_size)

        response = requests.put(
            upload_url,
            headers={
                "Content-Length": str(len(chunk_data)),
                "Content-Range": f"bytes {chunk_start}-{chunk_end}/{file_size}"
            },
            data=chunk_data
        )
        chunk_start = chunk_end + 1

print(f"Upload complete: {response.json()['name']}")
```

---

## Microsoft Graph API Reference

| Operation | Method | Endpoint |
|-----------|--------|----------|
| Search sites | GET | `/sites?search={query}` |
| Get site | GET | `/sites/{id}` |
| Get site by path | GET | `/sites/{host}:/sites/{path}` |
| List drives | GET | `/sites/{id}/drives` |
| List items in drive | GET | `/drives/{id}/root/children` |
| Upload file (<4 MB) | PUT | `/drives/{id}/root:/{filename}:/content` |
| Create upload session | POST | `/drives/{id}/root:/{filename}:/createUploadSession` |
| Download file | GET | `/drives/{id}/items/{id}/content` |
| List SharePoint lists | GET | `/sites/{id}/lists` |
| Create list | POST | `/sites/{id}/lists` |
| List items | GET | `/sites/{id}/lists/{id}/items` |
| Create list item | POST | `/sites/{id}/lists/{id}/items` |
| Search content | POST | `/search/query` |

---

## Best Practices

1. **Use site IDs** — Resolve site URL to ID once, then use IDs for subsequent calls
2. **Upload sessions** — Use `createUploadSession` for files larger than 4 MB
3. **Conflict behavior** — Set `@microsoft.graph.conflictBehavior` to `rename`, `replace`, or `fail`
4. **Pagination** — Use `@odata.nextLink` for large result sets
5. **Select fields** — Use `$select` and `$expand` to minimize response payload
6. **Search** — Use the `/search/query` endpoint for full-text search across all SharePoint content

---

## Limitations

| Constraint | Impact |
|------------|--------|
| Upload size | Direct PUT limited to 4 MB; use upload session for larger files |
| Rate limiting | SharePoint-specific throttling at ~1,200 requests per minute |
| List item limit | Lists support up to 30 million items but throttle at large scale |
| Search indexing | New content may take minutes to appear in search results |
| Permissions | Application permissions may require admin consent |

---

## Reference Guides

- **references/graph-api-sharepoint.md** — Complete Graph API SharePoint endpoints reference
- **references/list-management.md** — Guide to SharePoint list schemas, columns, and content types
