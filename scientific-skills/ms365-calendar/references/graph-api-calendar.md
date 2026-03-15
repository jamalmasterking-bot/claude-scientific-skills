# Microsoft Graph API — Calendar Endpoints Reference

## Base URL

```
https://graph.microsoft.com/v1.0
```

## Event Operations

| Operation | Method | Endpoint | Notes |
|-----------|--------|----------|-------|
| List events | GET | `/me/events` | All events in default calendar |
| Calendar view | GET | `/me/calendarView?startDateTime=...&endDateTime=...` | Expands recurring events |
| Get event | GET | `/me/events/{id}` | Single event details |
| Create event | POST | `/me/events` | Create in default calendar |
| Update event | PATCH | `/me/events/{id}` | Modify event properties |
| Delete event | DELETE | `/me/events/{id}` | Cancel and notify attendees |
| Accept | POST | `/me/events/{id}/accept` | Accept invitation |
| Tentatively accept | POST | `/me/events/{id}/tentativelyAccept` | Tentative response |
| Decline | POST | `/me/events/{id}/decline` | Decline invitation |

## Scheduling

| Operation | Method | Endpoint |
|-----------|--------|----------|
| Get schedule (free/busy) | POST | `/me/calendar/getSchedule` |
| Find meeting times | POST | `/me/findMeetingTimes` |
| List rooms | GET | `/me/findRooms` |
| List room lists | GET | `/me/findRoomLists` |

## Calendar Management

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List calendars | GET | `/me/calendars` |
| Create calendar | POST | `/me/calendars` |
| Get calendar | GET | `/me/calendars/{id}` |
| Update calendar | PATCH | `/me/calendars/{id}` |
| Delete calendar | DELETE | `/me/calendars/{id}` |

## Recurrence Patterns

### Weekly Pattern

```json
{
    "pattern": {
        "type": "weekly",
        "interval": 1,
        "daysOfWeek": ["monday", "wednesday", "friday"]
    },
    "range": {
        "type": "endDate",
        "startDate": "2026-03-16",
        "endDate": "2026-12-31"
    }
}
```

### Monthly Pattern

```json
{
    "pattern": {
        "type": "absoluteMonthly",
        "interval": 1,
        "dayOfMonth": 15
    },
    "range": {
        "type": "numbered",
        "startDate": "2026-03-15",
        "numberOfOccurrences": 12
    }
}
```

## DateTime Format

Always use ISO 8601 with explicit timezone:

```json
{
    "dateTime": "2026-03-20T10:00:00",
    "timeZone": "America/New_York"
}
```

## Permissions Reference

| Permission | Type | Description |
|------------|------|-------------|
| Calendars.Read | Delegated | Read user calendars |
| Calendars.ReadWrite | Delegated | Read and write user calendars |
| Calendars.Read.Shared | Delegated | Read shared calendars |
| Schedule.Read.All | Application | Read free/busy schedule of all users |
