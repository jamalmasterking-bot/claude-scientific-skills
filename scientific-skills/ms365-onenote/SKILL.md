---
name: ms365-onenote
description: "Use this skill when the user wants to interact with OneNote via Microsoft Graph API. Triggers include: any mention of 'onenote', 'notebook', 'notes', 'note-taking', or requests to create, read, or manage OneNote notebooks, sections, and pages. Also use for extracting content from OneNote pages, creating notes programmatically, or organizing notebook sections. Do NOT use for general document creation (use docx) or task management."
license: MIT
metadata:
    skill-author: K-Dense Inc.
    source: Adapted from Microsoft Graph API OneNote documentation and openclaw/skills (cvsloane/m365-skill)
---

# Microsoft 365 OneNote — Notebooks, Sections & Pages

Access, create, and manage OneNote notebooks, sections, and pages via the Microsoft Graph API.

---

## When to Use This Skill

- User asks about their OneNote notebooks or notes
- User mentions "onenote", "notebook", "notes", or "note-taking"
- User wants to create notes or pages in OneNote
- User needs to read or extract content from OneNote pages
- User wants to organize notebooks, sections, or section groups
- User needs to search across OneNote content

---

## Core Capabilities

1. **Notebooks** — List, create, and manage notebooks
2. **Sections** — Create and organize sections within notebooks
3. **Pages** — Create, read, update, and delete pages
4. **Content Extraction** — Read page content as HTML
5. **Search** — Search across all OneNote content
6. **Images & Attachments** — Add images and file attachments to pages

---

## Prerequisites

### Azure App Registration

Add these API permissions:
- `Notes.Read` — Read user OneNote notebooks
- `Notes.ReadWrite` — Read and write user OneNote notebooks
- `Notes.Read.All` — Read all notebooks the user can access
- `Notes.Create` — Create new notebooks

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

### List Notebooks

```python
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/onenote/notebooks",
    headers=headers
)
notebooks = response.json().get("value", [])
for nb in notebooks:
    print(f"{nb['displayName']} (ID: {nb['id']})")
    print(f"  Created: {nb['createdDateTime']}")
    print(f"  URL: {nb['links']['oneNoteWebUrl']['href']}")
```

### List Sections in a Notebook

```python
notebook_id = "your-notebook-id"
response = requests.get(
    f"https://graph.microsoft.com/v1.0/me/onenote/notebooks/{notebook_id}/sections",
    headers=headers
)
sections = response.json().get("value", [])
for section in sections:
    print(f"  Section: {section['displayName']} (ID: {section['id']})")
```

### List Pages in a Section

```python
section_id = "your-section-id"
response = requests.get(
    f"https://graph.microsoft.com/v1.0/me/onenote/sections/{section_id}/pages"
    "?$orderby=createdDateTime desc&$top=20",
    headers=headers
)
pages = response.json().get("value", [])
for page in pages:
    print(f"  {page['title']} — {page['createdDateTime']}")
```

### Read Page Content

```python
page_id = "your-page-id"
response = requests.get(
    f"https://graph.microsoft.com/v1.0/me/onenote/pages/{page_id}/content",
    headers={**headers, "Accept": "text/html"}
)
html_content = response.text
print(html_content)
```

### Create a New Page

```python
section_id = "your-section-id"

page_html = """
<!DOCTYPE html>
<html>
<head>
    <title>Meeting Notes — March 15, 2026</title>
</head>
<body>
    <h1>Meeting Notes</h1>
    <p>Date: March 15, 2026</p>
    <h2>Attendees</h2>
    <ul>
        <li>Alice Smith</li>
        <li>Bob Jones</li>
    </ul>
    <h2>Discussion Points</h2>
    <ol>
        <li>Q2 roadmap review</li>
        <li>Resource allocation</li>
        <li>Timeline adjustments</li>
    </ol>
    <h2>Action Items</h2>
    <table>
        <tr><th>Task</th><th>Owner</th><th>Due</th></tr>
        <tr><td>Update roadmap doc</td><td>Alice</td><td>Mar 20</td></tr>
        <tr><td>Schedule follow-up</td><td>Bob</td><td>Mar 18</td></tr>
    </table>
</body>
</html>
"""

response = requests.post(
    f"https://graph.microsoft.com/v1.0/me/onenote/sections/{section_id}/pages",
    headers={**headers, "Content-Type": "text/html"},
    data=page_html
)
print(f"Page created: {response.json()['title']}")
```

### Create a Notebook

```python
new_notebook = {
    "displayName": "Research Notes 2026"
}

response = requests.post(
    "https://graph.microsoft.com/v1.0/me/onenote/notebooks",
    headers={**headers, "Content-Type": "application/json"},
    json=new_notebook
)
print(f"Notebook created: {response.json()['displayName']}")
```

---

## Workflows

### Workflow 1: Meeting Notes Template

1. **Create a section** for the meeting series
2. **Create a page** with structured HTML (attendees, agenda, notes, action items)
3. **Add images** if needed (diagrams, screenshots)
4. **Link to related pages** using OneNote internal links

### Workflow 2: Research Note Collection

```python
# Search across all OneNote content
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/onenote/pages"
    "?$search=quantum computing&$top=10&$select=title,createdDateTime,parentSection",
    headers=headers
)
results = response.json().get("value", [])
for page in results:
    print(f"{page['title']} — {page['createdDateTime']}")
```

### Workflow 3: Page Update (Append Content)

```python
page_id = "your-page-id"

# Append content to an existing page
update_body = [{
    "target": "body",
    "action": "append",
    "content": "<h2>Updated: March 15, 2026</h2><p>New findings added based on latest experiments.</p>"
}]

requests.patch(
    f"https://graph.microsoft.com/v1.0/me/onenote/pages/{page_id}/content",
    headers={**headers, "Content-Type": "application/json"},
    json=update_body
)
```

---

## Microsoft Graph API Reference

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List notebooks | GET | `/me/onenote/notebooks` |
| Create notebook | POST | `/me/onenote/notebooks` |
| List sections | GET | `/me/onenote/notebooks/{id}/sections` |
| Create section | POST | `/me/onenote/notebooks/{id}/sections` |
| List pages | GET | `/me/onenote/sections/{id}/pages` |
| Create page | POST | `/me/onenote/sections/{id}/pages` |
| Get page content | GET | `/me/onenote/pages/{id}/content` |
| Update page | PATCH | `/me/onenote/pages/{id}/content` |
| Delete page | DELETE | `/me/onenote/pages/{id}` |
| Search pages | GET | `/me/onenote/pages?$search={query}` |

---

## Best Practices

1. **HTML content** — Pages are created and read as HTML; use well-formed HTML
2. **Page titles** — Set the `<title>` element in the `<head>` section
3. **Append vs replace** — Use PATCH with `action: "append"` to add content without overwriting
4. **Images** — Embed images using `<img>` tags with base64 data or URLs
5. **Tables** — Use standard HTML `<table>` elements for structured data
6. **Search** — Use `$search` query parameter for full-text search across pages

---

## Limitations

| Constraint | Impact |
|------------|--------|
| Page size | Max ~50 MB per page including images |
| HTML subset | OneNote supports a subset of HTML elements |
| Create only | Some content types (ink, embedded files) are read-only via API |
| Rate limiting | Standard Graph API throttling applies |
| Content format | Page content returned as HTML, not editable in-place for all elements |

---

## Reference Guides

- **references/graph-api-onenote.md** — Complete Graph API OneNote endpoints reference
- **references/page-html-format.md** — Supported HTML elements and formatting for OneNote pages
