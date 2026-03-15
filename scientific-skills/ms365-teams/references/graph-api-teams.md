# Microsoft Graph API — Teams Endpoints Reference

## Base URL

```
https://graph.microsoft.com/v1.0
```

## Team Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List joined teams | GET | `/me/joinedTeams` |
| Get team | GET | `/teams/{id}` |
| Create team | POST | `/teams` |
| Update team | PATCH | `/teams/{id}` |
| Delete team | DELETE | `/groups/{id}` |
| Archive team | POST | `/teams/{id}/archive` |
| Unarchive team | POST | `/teams/{id}/unarchive` |

## Channel Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List channels | GET | `/teams/{id}/channels` |
| Get channel | GET | `/teams/{id}/channels/{id}` |
| Create channel | POST | `/teams/{id}/channels` |
| Update channel | PATCH | `/teams/{id}/channels/{id}` |
| Delete channel | DELETE | `/teams/{id}/channels/{id}` |

## Message Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List channel messages | GET | `/teams/{id}/channels/{id}/messages` |
| Post channel message | POST | `/teams/{id}/channels/{id}/messages` |
| Reply to message | POST | `/teams/{id}/channels/{id}/messages/{id}/replies` |
| List chat messages | GET | `/chats/{id}/messages` |
| Send chat message | POST | `/chats/{id}/messages` |

## Membership Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List members | GET | `/teams/{id}/members` |
| Add member | POST | `/teams/{id}/members` |
| Remove member | DELETE | `/teams/{id}/members/{id}` |
| Update member role | PATCH | `/teams/{id}/members/{id}` |

## Chat Operations

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List chats | GET | `/me/chats` |
| Get chat | GET | `/chats/{id}` |
| Create chat | POST | `/chats` |
| List chat members | GET | `/chats/{id}/members` |

## Permissions Reference

| Permission | Type | Description |
|------------|------|-------------|
| Team.ReadBasic.All | Delegated | Read team names and descriptions |
| TeamMember.ReadWrite.All | Delegated | Add and remove team members |
| Channel.ReadBasic.All | Delegated | Read channel names and descriptions |
| ChannelMessage.Send | Delegated | Send channel messages |
| Chat.ReadWrite | Delegated | Read and send chat messages |
| Chat.Create | Delegated | Create new chats |
