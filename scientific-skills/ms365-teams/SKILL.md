---
name: ms365-teams
description: "Use this skill when the user wants to interact with Microsoft Teams via the Graph API. Triggers include: any mention of 'teams', 'teams chat', 'teams message', 'channel', 'teams meeting', or requests to send messages in Teams channels, manage teams and channels, access chat history, or work with Teams apps. Also use for creating teams, managing members, and posting adaptive cards. Do NOT use for email (use ms365-outlook) or calendar-only tasks (use ms365-calendar)."
license: MIT
metadata:
    skill-author: K-Dense Inc.
    source: Adapted from Microsoft Graph API Teams documentation and openclaw/skills
---

# Microsoft 365 Teams — Chat, Channel & Team Management

Send messages, manage teams and channels, access chats, and automate Teams workflows via the Microsoft Graph API.

---

## When to Use This Skill

- User asks to send or read Teams messages
- User mentions "teams", "channel", "teams chat", or "teams meeting"
- User wants to create or manage teams and channels
- User needs to post to a Teams channel programmatically
- User wants to access chat history or search Teams conversations
- User needs to manage Teams membership or settings

---

## Core Capabilities

1. **Chat Messages** — Send, read, and list chat messages
2. **Channel Posts** — Post messages to Teams channels with rich formatting
3. **Team Management** — Create teams, add/remove members, configure settings
4. **Channel Management** — Create, update, and list channels
5. **Adaptive Cards** — Post interactive adaptive cards to channels and chats
6. **Meeting Management** — Create and manage Teams meetings (online events)
7. **Apps & Tabs** — Install and configure apps and tabs within teams

---

## Prerequisites

### Azure App Registration

Add these API permissions:
- `Chat.ReadWrite` — Read and send chat messages
- `ChannelMessage.Send` — Post messages to channels
- `Team.ReadBasic.All` — Read team info
- `TeamMember.ReadWrite.All` — Manage team membership
- `Channel.ReadBasic.All` — Read channel info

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

### List Joined Teams

```python
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/joinedTeams",
    headers=headers
)
teams = response.json().get("value", [])
for team in teams:
    print(f"{team['displayName']} (ID: {team['id']})")
```

### List Channels in a Team

```python
team_id = "your-team-id"
response = requests.get(
    f"https://graph.microsoft.com/v1.0/teams/{team_id}/channels",
    headers=headers
)
channels = response.json().get("value", [])
for ch in channels:
    print(f"#{ch['displayName']} (ID: {ch['id']})")
```

### Post a Message to a Channel

```python
team_id = "your-team-id"
channel_id = "your-channel-id"

message = {
    "body": {
        "contentType": "html",
        "content": "<h2>Deployment Complete</h2><p>v2.5.0 deployed to production successfully.</p>"
    }
}

response = requests.post(
    f"https://graph.microsoft.com/v1.0/teams/{team_id}/channels/{channel_id}/messages",
    headers={**headers, "Content-Type": "application/json"},
    json=message
)
print(f"Message posted: {response.json().get('id')}")
```

### Send a Chat Message

```python
chat_id = "your-chat-id"

message = {
    "body": {
        "content": "Hey, can you review the PR when you get a chance?"
    }
}

requests.post(
    f"https://graph.microsoft.com/v1.0/chats/{chat_id}/messages",
    headers={**headers, "Content-Type": "application/json"},
    json=message
)
```

### Post an Adaptive Card

```python
adaptive_card_message = {
    "body": {
        "contentType": "html",
        "content": '<attachment id="card1"></attachment>'
    },
    "attachments": [{
        "id": "card1",
        "contentType": "application/vnd.microsoft.card.adaptive",
        "content": '{"type":"AdaptiveCard","$schema":"http://adaptivecards.io/schemas/adaptive-card.json","version":"1.4","body":[{"type":"TextBlock","text":"Build Status: PASSED","weight":"Bolder","size":"Large","color":"Good"},{"type":"FactSet","facts":[{"title":"Branch","value":"main"},{"title":"Commit","value":"abc1234"},{"title":"Duration","value":"3m 42s"}]}]}'
    }]
}

requests.post(
    f"https://graph.microsoft.com/v1.0/teams/{team_id}/channels/{channel_id}/messages",
    headers={**headers, "Content-Type": "application/json"},
    json=adaptive_card_message
)
```

---

## Workflows

### Workflow 1: Create a New Team

```python
new_team = {
    "template@odata.bind": "https://graph.microsoft.com/v1.0/teamsTemplates('standard')",
    "displayName": "Project Alpha",
    "description": "Team for Project Alpha collaboration",
    "members": [
        {
            "@odata.type": "#microsoft.graph.aadUserConversationMember",
            "roles": ["owner"],
            "user@odata.bind": "https://graph.microsoft.com/v1.0/users('owner-user-id')"
        }
    ]
}

response = requests.post(
    "https://graph.microsoft.com/v1.0/teams",
    headers={**headers, "Content-Type": "application/json"},
    json=new_team
)
# Team creation is async — check the Location header for status
print(f"Team creation initiated: {response.headers.get('Location')}")
```

### Workflow 2: Channel Notifications Bot

1. **List channels**: `GET /teams/{id}/channels`
2. **Subscribe to changes**: `POST /subscriptions` with resource `/teams/{id}/channels/{id}/messages`
3. **Process notifications** and post responses
4. **Post status updates** with adaptive cards

### Workflow 3: Team Membership Management

```python
# Add a member to a team
member = {
    "@odata.type": "#microsoft.graph.aadUserConversationMember",
    "roles": ["member"],
    "user@odata.bind": f"https://graph.microsoft.com/v1.0/users('{user_id}')"
}

requests.post(
    f"https://graph.microsoft.com/v1.0/teams/{team_id}/members",
    headers={**headers, "Content-Type": "application/json"},
    json=member
)
```

---

## Microsoft Graph API Reference

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List joined teams | GET | `/me/joinedTeams` |
| Get team | GET | `/teams/{id}` |
| Create team | POST | `/teams` |
| List channels | GET | `/teams/{id}/channels` |
| Create channel | POST | `/teams/{id}/channels` |
| Post channel message | POST | `/teams/{id}/channels/{id}/messages` |
| List channel messages | GET | `/teams/{id}/channels/{id}/messages` |
| List chats | GET | `/me/chats` |
| Send chat message | POST | `/chats/{id}/messages` |
| List chat messages | GET | `/chats/{id}/messages` |
| Add team member | POST | `/teams/{id}/members` |
| Remove team member | DELETE | `/teams/{id}/members/{id}` |

---

## Best Practices

1. **HTML content** — Use `contentType: "html"` for rich formatting in channel posts
2. **Adaptive cards** — Use Adaptive Cards for interactive content (approvals, forms, status updates)
3. **Throttling** — Teams APIs have stricter rate limits than other Graph APIs; use exponential backoff
4. **Async operations** — Team creation is asynchronous; poll the `Location` header for completion
5. **Permissions** — Prefer delegated permissions for user-context operations
6. **@mentions** — Use `<at id="0">User Name</at>` with `mentions` array for user mentions

---

## Limitations

| Constraint | Impact |
|------------|--------|
| Rate limiting | Teams endpoints are more heavily throttled |
| Async team creation | Team provisioning takes up to 15 minutes |
| Message size | Channel messages limited to ~28 KB of content |
| Application permissions | Some chat operations require delegated (user) auth only |
| Adaptive Cards | Schema version must be compatible with Teams client |

---

## Reference Guides

- **references/graph-api-teams.md** — Complete Graph API Teams endpoints reference
- **references/adaptive-cards.md** — Guide to building adaptive cards for Teams
