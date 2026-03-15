# CLI for Microsoft 365 — Automation Recipes

## CI/CD Authentication

```bash
# App-only login with client secret (for CI/CD pipelines)
m365 login --authType secret --appId "$APP_ID" --tenant "$TENANT_ID" --secret "$CLIENT_SECRET"

# App-only login with certificate
m365 login --authType certificate --appId "$APP_ID" --tenant "$TENANT_ID" --certificateFile ./cert.pem
```

## Bulk Site Provisioning

```bash
#!/bin/bash
# Create multiple sites from CSV
# CSV format: Title,Alias,Template
while IFS=, read -r title alias template; do
    if [ "$template" = "Communication" ]; then
        m365 spo site add --type CommunicationSite --title "$title" --url "https://contoso.sharepoint.com/sites/$alias"
    else
        m365 spo site add --type TeamSite --title "$title" --alias "$alias"
    fi
    echo "Created: $title"
done < sites.csv
```

## Site Health Report

```bash
#!/bin/bash
# Generate a report of all sites with storage usage
echo "Site,URL,StorageUsed,LastModified"
m365 spo site list --output json | jq -r '.[] | [.Title, .Url, .StorageUsageCurrent, .LastContentModifiedDate] | @csv'
```

## Teams Bulk Channel Creation

```bash
#!/bin/bash
TEAM_ID="your-team-id"
CHANNELS=("General-Updates" "Design" "Engineering" "QA" "Releases")

for channel in "${CHANNELS[@]}"; do
    m365 teams channel add --teamId "$TEAM_ID" --name "$channel" --description "$channel channel"
    echo "Created channel: $channel"
done
```

## External User Audit

```bash
#!/bin/bash
# List all external users across all sites
m365 spo site list --output json | jq -r '.[].Url' | while read -r url; do
    users=$(m365 spo externaluser list --siteUrl "$url" --output json 2>/dev/null)
    count=$(echo "$users" | jq 'length' 2>/dev/null)
    if [ "$count" -gt "0" ]; then
        echo "=== $url ($count external users) ==="
        echo "$users" | jq -r '.[].LoginName'
    fi
done
```

## Scheduled Report (Cron)

```bash
# Add to crontab: 0 8 * * 1 /path/to/weekly-report.sh

#!/bin/bash
# Weekly M365 health report
m365 login --authType secret --appId "$APP_ID" --tenant "$TENANT_ID" --secret "$CLIENT_SECRET"

echo "=== Service Health ==="
m365 tenant serviceannouncement health list --output json | jq '.[] | select(.Status != "ServiceOperational") | {Service: .Service, Status: .Status}'

echo "=== Active Issues ==="
m365 tenant serviceannouncement issue list --output json | jq '.[] | {Title: .Title, Status: .Classification}'
```

## JSON Processing with jq

```bash
# Filter teams by display name
m365 teams team list --output json | jq '.[] | select(.displayName | contains("Project"))'

# Get specific fields
m365 spo site list --output json | jq '[.[] | {title: .Title, url: .Url, storage: .StorageUsageCurrent}]'

# Count items
m365 spo listitem list --listTitle "Tasks" --webUrl "$SITE_URL" --output json | jq '[.[] | select(.fields.Status == "In Progress")] | length'
```
