---
name: ms365-outlook
description: "Use this skill when the user wants to read, send, search, or manage Outlook emails via Microsoft Graph API. Triggers include: any mention of 'outlook', 'email', 'inbox', 'send email', 'mail', 'microsoft mail', or requests to compose, reply, forward, search, flag, archive, or delete email messages. Also use when the user wants to manage email folders, set up mail rules, or work with attachments. Do NOT use for calendar events (use ms365-calendar), Teams messages (use ms365-teams), or general document tasks."
license: MIT
metadata:
    skill-author: K-Dense Inc.
    source: Adapted from openclaw/skills (cvsloane/ms365, jotamed/outlook) and Microsoft Graph API documentation
---

# Microsoft 365 Outlook — Email Management

Read, send, search, and manage Outlook emails programmatically via the Microsoft Graph API.

---

## When to Use This Skill

- User asks to read, send, or search emails
- User mentions "outlook", "inbox", "email", or "mail"
- User wants to compose, reply to, or forward messages
- User needs to manage email folders, attachments, or mail rules
- User wants to flag, archive, move, or delete messages
- User needs bulk email operations or email automation

---

## Core Capabilities

1. **Read Emails** — List inbox messages, read specific emails, filter by sender/subject/date
2. **Send Emails** — Compose and send new messages with optional attachments
3. **Reply & Forward** — Reply to or forward existing messages
4. **Search** — Full-text search across mailbox with filters
5. **Folder Management** — List, create, move messages between folders
6. **Attachments** — Download and upload file attachments
7. **Flags & Categories** — Flag messages for follow-up, assign categories
8. **Mail Rules** — Create inbox rules for automatic sorting

---

## Prerequisites

### Azure App Registration

1. Go to [Azure Portal](https://portal.azure.com) > Azure Active Directory > App registrations
2. Create a new registration with a redirect URI
3. Add API permissions:
   - `Mail.Read` — Read user mail
   - `Mail.ReadWrite` — Read and write user mail
   - `Mail.Send` — Send mail as user
4. Grant admin consent if required
5. Note the **Tenant ID**, **Client ID**, and create a **Client Secret**

### Authentication

```bash
# Environment variables for headless/automated access
export MS365_TENANT_ID="your-tenant-id"
export MS365_CLIENT_ID="your-client-id"
export MS365_CLIENT_SECRET="your-client-secret"
```

For interactive use, device code flow requires no environment variables.

### Python Dependencies

```bash
pip install msal requests
```

---

## Quick Start

### List Recent Emails

```python
import msal
import requests

# Authenticate
app = msal.ConfidentialClientApplication(
    client_id=CLIENT_ID,
    client_credential=CLIENT_SECRET,
    authority=f"https://login.microsoftonline.com/{TENANT_ID}"
)
token = app.acquire_token_for_client(scopes=["https://graph.microsoft.com/.default"])

headers = {"Authorization": f"Bearer {token['access_token']}"}

# List recent messages
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/messages?$top=10&$orderby=receivedDateTime desc",
    headers=headers
)
messages = response.json().get("value", [])
for msg in messages:
    print(f"From: {msg['from']['emailAddress']['address']}")
    print(f"Subject: {msg['subject']}")
    print(f"Date: {msg['receivedDateTime']}")
    print("---")
```

### Send an Email

```python
email_body = {
    "message": {
        "subject": "Meeting Follow-up",
        "body": {
            "contentType": "HTML",
            "content": "<p>Thank you for the meeting today.</p>"
        },
        "toRecipients": [
            {"emailAddress": {"address": "recipient@example.com"}}
        ]
    },
    "saveToSentItems": True
}

response = requests.post(
    "https://graph.microsoft.com/v1.0/me/sendMail",
    headers={**headers, "Content-Type": "application/json"},
    json=email_body
)
print("Email sent!" if response.status_code == 202 else f"Error: {response.status_code}")
```

### Search Emails

```python
# Search for emails containing "quarterly report"
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/messages?$search=\"quarterly report\"&$top=10",
    headers=headers
)
results = response.json().get("value", [])
for msg in results:
    print(f"{msg['subject']} — from {msg['from']['emailAddress']['address']}")
```

### Reply to an Email

```python
message_id = "AAMkAGI2..."  # ID of the message to reply to

reply_body = {
    "message": {
        "toRecipients": [
            {"emailAddress": {"address": "sender@example.com"}}
        ]
    },
    "comment": "Thanks for the update. I'll review and get back to you."
}

requests.post(
    f"https://graph.microsoft.com/v1.0/me/messages/{message_id}/reply",
    headers={**headers, "Content-Type": "application/json"},
    json=reply_body
)
```

---

## Workflows

### Workflow 1: Email Triage and Organization

1. **Fetch unread messages**: `GET /me/messages?$filter=isRead eq false&$top=50`
2. **Categorize by sender/subject** using filters or search
3. **Move to folders**: `POST /me/messages/{id}/move` with `{"destinationId": "folder-id"}`
4. **Flag important items**: `PATCH /me/messages/{id}` with `{"flag": {"flagStatus": "flagged"}}`
5. **Mark as read**: `PATCH /me/messages/{id}` with `{"isRead": true}`

### Workflow 2: Bulk Email Operations

```python
# Fetch all unread emails from a specific sender
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/messages"
    "?$filter=from/emailAddress/address eq 'notifications@example.com' and isRead eq false"
    "&$top=100",
    headers=headers
)

# Mark them all as read
for msg in response.json().get("value", []):
    requests.patch(
        f"https://graph.microsoft.com/v1.0/me/messages/{msg['id']}",
        headers={**headers, "Content-Type": "application/json"},
        json={"isRead": True}
    )
```

### Workflow 3: Email with Attachments

```python
import base64

# Send email with attachment
with open("report.pdf", "rb") as f:
    content_bytes = base64.b64encode(f.read()).decode("utf-8")

email_body = {
    "message": {
        "subject": "Quarterly Report",
        "body": {"contentType": "Text", "content": "Please find the report attached."},
        "toRecipients": [{"emailAddress": {"address": "team@example.com"}}],
        "attachments": [{
            "@odata.type": "#microsoft.graph.fileAttachment",
            "name": "report.pdf",
            "contentType": "application/pdf",
            "contentBytes": content_bytes
        }]
    }
}

requests.post(
    "https://graph.microsoft.com/v1.0/me/sendMail",
    headers={**headers, "Content-Type": "application/json"},
    json=email_body
)
```

---

## Microsoft Graph API Reference

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List messages | GET | `/me/messages` |
| Get message | GET | `/me/messages/{id}` |
| Send mail | POST | `/me/sendMail` |
| Reply | POST | `/me/messages/{id}/reply` |
| Forward | POST | `/me/messages/{id}/forward` |
| Move message | POST | `/me/messages/{id}/move` |
| Delete message | DELETE | `/me/messages/{id}` |
| List folders | GET | `/me/mailFolders` |
| Create folder | POST | `/me/mailFolders` |
| Search | GET | `/me/messages?$search="query"` |
| List attachments | GET | `/me/messages/{id}/attachments` |
| Create mail rule | POST | `/me/mailFolders/inbox/messageRules` |

---

## Best Practices

1. **Confirm before sending** — Always verify recipient and content before calling sendMail
2. **Use `$select`** — Limit returned fields to reduce payload: `?$select=subject,from,receivedDateTime`
3. **Pagination** — Use `@odata.nextLink` for results exceeding page size
4. **Rate limits** — Microsoft Graph enforces throttling; implement exponential backoff
5. **Batch requests** — Use `POST /$batch` for multiple operations in a single call
6. **HTML content** — Use `contentType: "HTML"` for rich formatting in email bodies
7. **Token refresh** — Access tokens expire after ~1 hour; implement automatic refresh

---

## Limitations

| Constraint | Impact |
|------------|--------|
| Token expiry | Access tokens expire after ~1 hour |
| Rate limiting | Graph API throttles at ~10,000 requests per 10 minutes |
| Attachment size | Max 4 MB inline; use upload session for larger files |
| Search scope | `$search` queries the 100 most recent messages by default |
| Permissions | Delegated vs application permissions affect access scope |

---

## Reference Guides

- **references/graph-api-mail.md** — Complete Graph API mail endpoints reference
- **references/authentication.md** — OAuth2 setup and token management guide
