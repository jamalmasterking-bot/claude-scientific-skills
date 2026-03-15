---
name: ms365-onedrive
description: "Use this skill when the user wants to interact with OneDrive via Microsoft Graph API. Triggers include: any mention of 'onedrive', 'cloud storage', 'my files', 'my documents', or requests to upload, download, browse, search, or share files on OneDrive. Also use for file versioning, sharing links, and folder management. Do NOT use for SharePoint document libraries (use ms365-sharepoint) or email attachments (use ms365-outlook)."
license: MIT
metadata:
    skill-author: K-Dense Inc.
    source: Adapted from openclaw/skills (cvsloane/ms365) and Microsoft Graph API documentation
---

# Microsoft 365 OneDrive — Cloud File Storage & Sharing

Browse, upload, download, search, and share files on OneDrive via the Microsoft Graph API.

---

## When to Use This Skill

- User asks about their OneDrive files or cloud storage
- User mentions "onedrive", "my files", "my documents", or "cloud storage"
- User wants to upload, download, or manage files on OneDrive
- User needs to share files or create sharing links
- User wants to search for files in OneDrive
- User needs file version history or restore previous versions

---

## Core Capabilities

1. **Browse Files** — List files and folders in OneDrive
2. **Upload Files** — Upload files (small and large) to OneDrive
3. **Download Files** — Download files from OneDrive
4. **Search** — Search for files by name or content
5. **Share** — Create sharing links and manage permissions
6. **Versioning** — View file version history and restore previous versions
7. **Folder Management** — Create, rename, move, and delete folders

---

## Prerequisites

### Azure App Registration

Add these API permissions:
- `Files.Read` — Read user files
- `Files.ReadWrite` — Read and write user files
- `Files.Read.All` — Read all files user can access
- `Files.ReadWrite.All` — Read and write all files user can access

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

### List Root Files

```python
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/drive/root/children",
    headers=headers
)
items = response.json().get("value", [])
for item in items:
    item_type = "Folder" if "folder" in item else "File"
    size = item.get("size", 0)
    print(f"[{item_type}] {item['name']}  ({size:,} bytes)")
```

### Browse a Specific Folder

```python
# By path
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/drive/root:/Documents/Projects:/children",
    headers=headers
)
items = response.json().get("value", [])
for item in items:
    print(f"  {item['name']}")
```

### Upload a File (< 4 MB)

```python
file_name = "notes.txt"
with open(file_name, "rb") as f:
    response = requests.put(
        f"https://graph.microsoft.com/v1.0/me/drive/root:/{file_name}:/content",
        headers={**headers, "Content-Type": "application/octet-stream"},
        data=f
    )
print(f"Uploaded: {response.json()['name']}")
```

### Upload a Large File (> 4 MB)

```python
import os

file_path = "dataset.zip"
file_size = os.path.getsize(file_path)

# Create upload session
session = requests.post(
    f"https://graph.microsoft.com/v1.0/me/drive/root:/{os.path.basename(file_path)}:/createUploadSession",
    headers={**headers, "Content-Type": "application/json"},
    json={"item": {"@microsoft.graph.conflictBehavior": "rename"}}
).json()

# Upload in 10 MB chunks
chunk_size = 10 * 1024 * 1024
with open(file_path, "rb") as f:
    start = 0
    while start < file_size:
        end = min(start + chunk_size, file_size) - 1
        chunk = f.read(chunk_size)
        response = requests.put(
            session["uploadUrl"],
            headers={
                "Content-Length": str(len(chunk)),
                "Content-Range": f"bytes {start}-{end}/{file_size}"
            },
            data=chunk
        )
        start = end + 1

print(f"Upload complete: {response.json()['name']}")
```

### Download a File

```python
# By path
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/drive/root:/Documents/report.pdf:/content",
    headers=headers,
    allow_redirects=True
)
with open("report.pdf", "wb") as f:
    f.write(response.content)
```

### Search Files

```python
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/drive/root/search(q='quarterly report')",
    headers=headers
)
results = response.json().get("value", [])
for item in results:
    print(f"{item['name']} — {item['webUrl']}")
```

### Create a Sharing Link

```python
item_id = "your-item-id"
share_body = {
    "type": "view",  # "view", "edit", or "embed"
    "scope": "organization"  # "anonymous", "organization", or "users"
}

response = requests.post(
    f"https://graph.microsoft.com/v1.0/me/drive/items/{item_id}/createLink",
    headers={**headers, "Content-Type": "application/json"},
    json=share_body
)
print(f"Share link: {response.json()['link']['webUrl']}")
```

---

## Workflows

### Workflow 1: File Version Management

```python
item_id = "your-item-id"

# List versions
response = requests.get(
    f"https://graph.microsoft.com/v1.0/me/drive/items/{item_id}/versions",
    headers=headers
)
versions = response.json().get("value", [])
for v in versions:
    print(f"Version {v['id']} — {v['lastModifiedDateTime']} — {v['size']} bytes")

# Restore a specific version
version_id = "1.0"
requests.post(
    f"https://graph.microsoft.com/v1.0/me/drive/items/{item_id}/versions/{version_id}/restoreVersion",
    headers=headers
)
```

### Workflow 2: Folder Operations

```python
# Create a folder
new_folder = {
    "name": "Project Files",
    "folder": {},
    "@microsoft.graph.conflictBehavior": "rename"
}

response = requests.post(
    "https://graph.microsoft.com/v1.0/me/drive/root/children",
    headers={**headers, "Content-Type": "application/json"},
    json=new_folder
)

# Move a file to the new folder
folder_id = response.json()["id"]
requests.patch(
    f"https://graph.microsoft.com/v1.0/me/drive/items/{item_id}",
    headers={**headers, "Content-Type": "application/json"},
    json={"parentReference": {"id": folder_id}}
)
```

---

## Microsoft Graph API Reference

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List root items | GET | `/me/drive/root/children` |
| List folder items | GET | `/me/drive/root:/{path}:/children` |
| Get item by path | GET | `/me/drive/root:/{path}` |
| Upload small file | PUT | `/me/drive/root:/{filename}:/content` |
| Create upload session | POST | `/me/drive/root:/{filename}:/createUploadSession` |
| Download file | GET | `/me/drive/items/{id}/content` |
| Search | GET | `/me/drive/root/search(q='{query}')` |
| Create folder | POST | `/me/drive/root/children` |
| Move/rename item | PATCH | `/me/drive/items/{id}` |
| Delete item | DELETE | `/me/drive/items/{id}` |
| Create sharing link | POST | `/me/drive/items/{id}/createLink` |
| List versions | GET | `/me/drive/items/{id}/versions` |
| Restore version | POST | `/me/drive/items/{id}/versions/{id}/restoreVersion` |

---

## Best Practices

1. **Upload sessions** — Use `createUploadSession` for files larger than 4 MB
2. **Conflict handling** — Set `@microsoft.graph.conflictBehavior` appropriately
3. **Path encoding** — URL-encode special characters in file paths
4. **Pagination** — Handle `@odata.nextLink` for large directories
5. **Delta queries** — Use `/me/drive/root/delta` to track changes efficiently
6. **Sharing scope** — Use `organization` scope for internal sharing; `anonymous` for external

---

## Limitations

| Constraint | Impact |
|------------|--------|
| Upload size (direct) | PUT limited to 4 MB; use upload session for larger |
| File name restrictions | Cannot contain `\ / : * ? " < > \|` |
| Path length | Max 400 characters for full path |
| Rate limiting | ~10,000 requests per 10 minutes |
| Storage quota | Depends on M365 license (1 TB default for Business) |

---

## Reference Guides

- **references/graph-api-onedrive.md** — Complete Graph API OneDrive endpoints reference
- **references/sharing-permissions.md** — Guide to sharing links, permissions, and access control
