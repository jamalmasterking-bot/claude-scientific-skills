# Recurrence Patterns for Calendar Events

## Pattern Types

| Type | Description | Example |
|------|-------------|---------|
| `daily` | Every N days | Every 2 days |
| `weekly` | Specific days each week | Mon/Wed/Fri weekly |
| `absoluteMonthly` | Same day of month | 15th of every month |
| `relativeMonthly` | Relative day of month | Second Tuesday of each month |
| `absoluteYearly` | Same date each year | March 15 every year |
| `relativeYearly` | Relative day each year | Last Friday of December |

## Range Types

| Type | Description | Required Fields |
|------|-------------|----------------|
| `endDate` | Ends on a specific date | `startDate`, `endDate` |
| `numbered` | Ends after N occurrences | `startDate`, `numberOfOccurrences` |
| `noEnd` | No end date (infinite) | `startDate` |

## Examples

### Every Weekday

```json
{
    "pattern": {
        "type": "weekly",
        "interval": 1,
        "daysOfWeek": ["monday", "tuesday", "wednesday", "thursday", "friday"]
    },
    "range": {"type": "noEnd", "startDate": "2026-03-16"}
}
```

### Biweekly on Tuesdays

```json
{
    "pattern": {
        "type": "weekly",
        "interval": 2,
        "daysOfWeek": ["tuesday"]
    },
    "range": {"type": "noEnd", "startDate": "2026-03-17"}
}
```

### First Monday of Every Month

```json
{
    "pattern": {
        "type": "relativeMonthly",
        "interval": 1,
        "daysOfWeek": ["monday"],
        "index": "first"
    },
    "range": {"type": "endDate", "startDate": "2026-04-06", "endDate": "2026-12-31"}
}
```
