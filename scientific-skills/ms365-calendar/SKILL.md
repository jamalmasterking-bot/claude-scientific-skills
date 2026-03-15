---
name: ms365-calendar
description: "Use this skill when the user wants to view, create, update, or manage calendar events via Microsoft Graph API. Triggers include: any mention of 'calendar', 'schedule', 'meeting', 'appointment', 'event', 'availability', 'free/busy', 'schedule meeting', 'check calendar', or 'book a room'. Also use for recurring events, Teams meeting links, room booking, and availability checks. Do NOT use for email (use ms365-outlook) or task management (use ms365-onedrive)."
license: MIT
metadata:
    skill-author: K-Dense Inc.
    source: Adapted from openclaw/skills (cvsloane/ms365) and Microsoft Graph API documentation
---

# Microsoft 365 Calendar — Event & Schedule Management

View, create, update, and manage Outlook calendar events, check availability, and schedule meetings via the Microsoft Graph API.

---

## When to Use This Skill

- User asks about their schedule, meetings, or calendar
- User wants to create, update, or cancel a meeting
- User mentions "calendar", "schedule", "meeting", "appointment", or "event"
- User needs to check availability or free/busy times
- User wants to book rooms or create recurring events
- User wants to generate Teams meeting links for calendar events

---

## Core Capabilities

1. **View Events** — List today's, this week's, or upcoming calendar events
2. **Create Events** — Schedule new meetings with attendees, location, and body
3. **Update Events** — Modify time, attendees, location, or other event properties
4. **Delete Events** — Cancel meetings and notify attendees
5. **Recurring Events** — Create daily, weekly, or monthly recurring events
6. **Availability** — Check free/busy status for users and rooms
7. **Teams Meetings** — Auto-generate Teams meeting links
8. **Room Booking** — Find and book available meeting rooms

---

## Prerequisites

### Azure App Registration

Add these API permissions:
- `Calendars.Read` — Read user calendars
- `Calendars.ReadWrite` — Read and write user calendars
- `Calendars.Read.Shared` — Read shared calendars (optional)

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

### List Today's Events

```python
from datetime import datetime, timedelta
import requests

today = datetime.utcnow().replace(hour=0, minute=0, second=0).isoformat() + "Z"
tomorrow = (datetime.utcnow().replace(hour=0, minute=0, second=0) + timedelta(days=1)).isoformat() + "Z"

response = requests.get(
    f"https://graph.microsoft.com/v1.0/me/calendarView"
    f"?startDateTime={today}&endDateTime={tomorrow}"
    f"&$orderby=start/dateTime&$select=subject,start,end,location,isOnlineMeeting",
    headers=headers
)

events = response.json().get("value", [])
for event in events:
    print(f"{event['start']['dateTime'][:16]} - {event['subject']}")
    if event.get("location", {}).get("displayName"):
        print(f"  Location: {event['location']['displayName']}")
```

### Create a Meeting

```python
new_event = {
    "subject": "Project Kickoff",
    "start": {
        "dateTime": "2026-03-20T10:00:00",
        "timeZone": "America/New_York"
    },
    "end": {
        "dateTime": "2026-03-20T11:00:00",
        "timeZone": "America/New_York"
    },
    "location": {
        "displayName": "Conference Room A"
    },
    "attendees": [
        {"emailAddress": {"address": "colleague@example.com"}, "type": "required"},
        {"emailAddress": {"address": "manager@example.com"}, "type": "optional"}
    ],
    "body": {
        "contentType": "HTML",
        "content": "<p>Kickoff meeting for Q2 project planning.</p>"
    },
    "isOnlineMeeting": True,
    "onlineMeetingProvider": "teamsForBusiness"
}

response = requests.post(
    "https://graph.microsoft.com/v1.0/me/events",
    headers={**headers, "Content-Type": "application/json"},
    json=new_event
)
event = response.json()
print(f"Meeting created: {event['subject']}")
if event.get("onlineMeeting"):
    print(f"Teams link: {event['onlineMeeting']['joinUrl']}")
```

### Check Availability (Free/Busy)

```python
schedule_request = {
    "schedules": ["colleague@example.com", "room@example.com"],
    "startTime": {
        "dateTime": "2026-03-20T08:00:00",
        "timeZone": "America/New_York"
    },
    "endTime": {
        "dateTime": "2026-03-20T18:00:00",
        "timeZone": "America/New_York"
    },
    "availabilityViewInterval": 30  # minutes
}

response = requests.post(
    "https://graph.microsoft.com/v1.0/me/calendar/getSchedule",
    headers={**headers, "Content-Type": "application/json"},
    json=schedule_request
)

for schedule in response.json().get("value", []):
    print(f"\n{schedule['scheduleId']}:")
    print(f"  Availability: {schedule['availabilityView']}")
    # 0=free, 1=tentative, 2=busy, 3=oof, 4=working elsewhere
```

### Create Recurring Event

```python
recurring_event = {
    "subject": "Weekly Standup",
    "start": {"dateTime": "2026-03-16T09:00:00", "timeZone": "America/New_York"},
    "end": {"dateTime": "2026-03-16T09:30:00", "timeZone": "America/New_York"},
    "recurrence": {
        "pattern": {
            "type": "weekly",
            "interval": 1,
            "daysOfWeek": ["monday", "wednesday", "friday"]
        },
        "range": {
            "type": "endDate",
            "startDate": "2026-03-16",
            "endDate": "2026-06-30"
        }
    },
    "isOnlineMeeting": True,
    "onlineMeetingProvider": "teamsForBusiness"
}

requests.post(
    "https://graph.microsoft.com/v1.0/me/events",
    headers={**headers, "Content-Type": "application/json"},
    json=recurring_event
)
```

---

## Workflows

### Workflow 1: Meeting Room Booking

1. **Find available rooms**: `GET /me/findRooms` or `POST /me/findMeetingTimes`
2. **Check room availability**: `POST /me/calendar/getSchedule`
3. **Book room**: Create event with room as attendee and location

### Workflow 2: Schedule Optimization

1. **Get upcoming events**: `GET /me/calendarView?startDateTime=...&endDateTime=...`
2. **Find free slots**: `POST /me/findMeetingTimes` with attendees and constraints
3. **Suggest meeting times** based on all attendees' availability

---

## Microsoft Graph API Reference

| Operation | Method | Endpoint |
|-----------|--------|----------|
| List events | GET | `/me/events` |
| Get calendar view | GET | `/me/calendarView?startDateTime=...&endDateTime=...` |
| Create event | POST | `/me/events` |
| Update event | PATCH | `/me/events/{id}` |
| Delete event | DELETE | `/me/events/{id}` |
| Accept event | POST | `/me/events/{id}/accept` |
| Decline event | POST | `/me/events/{id}/decline` |
| Get schedule | POST | `/me/calendar/getSchedule` |
| Find meeting times | POST | `/me/findMeetingTimes` |
| List calendars | GET | `/me/calendars` |
| List rooms | GET | `/me/findRooms` |

---

## Best Practices

1. **Use ISO 8601** — Always specify dateTime in ISO 8601 format with timezone
2. **Default timezone** — Set `timeZone` explicitly; do not rely on UTC assumptions
3. **calendarView vs events** — Use `calendarView` for date ranges (expands recurring events); use `events` for single-event operations
4. **Pagination** — Handle `@odata.nextLink` for calendars with many events
5. **Teams meetings** — Set `isOnlineMeeting: true` and `onlineMeetingProvider: "teamsForBusiness"` to auto-generate Teams links
6. **Confirm before creating** — Always verify date, time, and attendees before creating events

---

## Limitations

| Constraint | Impact |
|------------|--------|
| Token expiry | Access tokens expire after ~1 hour |
| Rate limiting | Graph API throttles at ~10,000 requests per 10 minutes |
| Recurring events | Complex recurrence patterns require careful `pattern` + `range` specification |
| Room discovery | `findRooms` requires Exchange Online room lists to be configured |
| Shared calendars | Require additional permissions (`Calendars.Read.Shared`) |

---

## Reference Guides

- **references/graph-api-calendar.md** — Complete Graph API calendar endpoints reference
- **references/recurrence-patterns.md** — Guide to recurring event patterns and configurations
