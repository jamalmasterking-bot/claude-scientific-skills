# CLI for Microsoft 365 — Teams Commands Reference

## Team Commands

```bash
# List all teams
m365 teams team list --output json

# Get team details
m365 teams team get --id <team-id> --output json

# Create a team
m365 teams team add --name "Project Alpha" --description "Collaboration team"

# Archive a team
m365 teams team archive --id <team-id>

# Unarchive a team
m365 teams team unarchive --id <team-id>
```

## Channel Commands

```bash
# List channels in a team
m365 teams channel list --teamId <team-id> --output json

# Create a channel
m365 teams channel add --teamId <team-id> --name "Design" --description "Design discussions"

# Create a private channel
m365 teams channel add --teamId <team-id> --name "Leadership" --type private

# Remove a channel
m365 teams channel remove --teamId <team-id> --name "Old Channel" --confirm
```

## Message Commands

```bash
# Send a message to a channel
m365 teams message send --teamId <team-id> --channelId <channel-id> --message "Build complete!"

# List messages in a channel
m365 teams message list --teamId <team-id> --channelId <channel-id> --output json
```

## Membership Commands

```bash
# List team members
m365 teams user list --teamId <team-id> --output json

# Add a member
m365 teams user add --teamId <team-id> --userName user@contoso.com --role member

# Remove a member
m365 teams user remove --teamId <team-id> --userName user@contoso.com --confirm

# Set owner
m365 teams user set --teamId <team-id> --userName user@contoso.com --role owner
```

## App Commands

```bash
# List apps in a team
m365 teams app list --teamId <team-id> --output json

# Install an app
m365 teams app install --teamId <team-id> --appId <app-id>

# List available apps in catalog
m365 teams app list --output json
```

## Tab Commands

```bash
# List tabs in a channel
m365 teams tab list --teamId <team-id> --channelId <channel-id> --output json

# Add a website tab
m365 teams tab add --teamId <team-id> --channelId <channel-id> --appId "com.microsoft.teamspace.tab.web" --name "Dashboard" --contentUrl "https://dashboard.example.com"
```
