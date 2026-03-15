# SharePoint List Management Guide

## Creating a List with Columns

```json
POST /sites/{siteId}/lists
{
    "displayName": "Project Tracker",
    "columns": [
        {"name": "TaskName", "text": {}},
        {"name": "Status", "choice": {"choices": ["Not Started", "In Progress", "Done"]}},
        {"name": "Priority", "choice": {"choices": ["High", "Medium", "Low"]}},
        {"name": "DueDate", "dateTime": {}},
        {"name": "Assignee", "personOrGroup": {}},
        {"name": "Effort", "number": {}},
        {"name": "IsBlocked", "boolean": {}}
    ],
    "list": {"template": "genericList"}
}
```

## Column Types

| Type | JSON Key | Description |
|------|----------|-------------|
| Text | `text: {}` | Single line of text |
| Multi-line text | `text: {"allowMultipleLines": true}` | Rich text |
| Number | `number: {}` | Numeric values |
| Boolean | `boolean: {}` | Yes/No |
| DateTime | `dateTime: {}` | Date and time |
| Choice | `choice: {"choices": [...]}` | Dropdown selection |
| Person | `personOrGroup: {}` | User picker |
| Lookup | `lookup: {"listId": "...", "columnName": "..."}` | Reference to another list |
| Currency | `currency: {}` | Monetary values |
| Hyperlink | `hyperlinkOrPicture: {}` | URL |

## Adding List Items

```json
POST /sites/{siteId}/lists/{listId}/items
{
    "fields": {
        "TaskName": "Write documentation",
        "Status": "In Progress",
        "Priority": "High",
        "DueDate": "2026-03-25T00:00:00Z",
        "Effort": 8
    }
}
```

## Filtering and Sorting Items

```
GET /sites/{siteId}/lists/{listId}/items?$filter=fields/Status eq 'In Progress'&$orderby=fields/DueDate&$expand=fields
```

## Content Types

Lists can use content types to define item schemas:

```
GET /sites/{siteId}/lists/{listId}/contentTypes
POST /sites/{siteId}/lists/{listId}/contentTypes
```
