# Adaptive Cards for Microsoft Teams

## Overview

Adaptive Cards are platform-agnostic UI snippets authored in JSON. They render natively in Teams chats and channels.

## Basic Card Structure

```json
{
    "type": "AdaptiveCard",
    "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
    "version": "1.4",
    "body": [
        {
            "type": "TextBlock",
            "text": "Card Title",
            "weight": "Bolder",
            "size": "Large"
        }
    ]
}
```

## Common Elements

### TextBlock

```json
{"type": "TextBlock", "text": "Hello", "weight": "Bolder", "size": "Medium", "color": "Good"}
```

Colors: `Default`, `Dark`, `Light`, `Accent`, `Good`, `Warning`, `Attention`

### FactSet (Key-Value Pairs)

```json
{
    "type": "FactSet",
    "facts": [
        {"title": "Status", "value": "Deployed"},
        {"title": "Version", "value": "2.5.0"},
        {"title": "Duration", "value": "3m 42s"}
    ]
}
```

### Image

```json
{"type": "Image", "url": "https://example.com/logo.png", "size": "Medium"}
```

### ColumnSet (Side-by-Side Layout)

```json
{
    "type": "ColumnSet",
    "columns": [
        {"type": "Column", "width": "auto", "items": [{"type": "Image", "url": "..."}]},
        {"type": "Column", "width": "stretch", "items": [{"type": "TextBlock", "text": "Details"}]}
    ]
}
```

## Posting to Teams via Graph API

```python
message = {
    "body": {
        "contentType": "html",
        "content": '<attachment id="card1"></attachment>'
    },
    "attachments": [{
        "id": "card1",
        "contentType": "application/vnd.microsoft.card.adaptive",
        "content": json.dumps(card_payload)
    }]
}
```

## Version Compatibility

Use Adaptive Card schema version `1.4` or lower for broad Teams compatibility. Version `1.5+` features may not render on all Teams clients.

## Resources

- Designer: https://adaptivecards.io/designer/
- Schema reference: https://adaptivecards.io/explorer/
