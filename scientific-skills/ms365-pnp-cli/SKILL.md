---
name: ms365-pnp-cli
description: "Use this skill when the user wants to administer Microsoft 365 tenants using the CLI for Microsoft 365 (PnP CLI). Triggers include: any mention of 'PnP CLI', 'CLI for Microsoft 365', 'm365 cli', or requests to manage SharePoint sites, Teams, OneDrive, Power Platform, or tenant settings via command-line. Also use for site provisioning, PnP templates, permission management, and automation scripting. This skill covers the cross-platform CLI tool (formerly Office 365 CLI) for comprehensive M365 administration."
license: MIT
metadata:
    skill-author: K-Dense Inc.
    source: Adapted from CLI for Microsoft 365 documentation and LobeHub skills marketplace (m365-pnp-cli)
---

# CLI for Microsoft 365 (PnP CLI)

The official cross-platform command-line interface for administering Microsoft 365 tenants — SharePoint Online, Teams, OneDrive, Power Platform, groups, and tenant-level configuration.

---

## When to Use This Skill

- User asks to manage M365 resources from the command line
- User mentions "PnP CLI", "CLI for Microsoft 365", or "m365 cli"
- User wants to provision SharePoint sites, lists, or pages
- User needs to manage Teams, channels, or apps via CLI
- User wants to apply PnP provisioning templates
- User needs cross-platform M365 administration (Windows, macOS, Linux)

---

## Core Capabilities

1. **SharePoint Online** — Sites, lists, libraries, pages, columns, content types, permissions
2. **Microsoft Teams** — Teams, channels, apps, tabs, messages
3. **OneDrive** — File and folder operations
4. **Microsoft 365 Groups** — Create, manage, and configure groups
5. **Power Platform** — Power Apps, Power Automate flows
6. **Tenant Administration** — Settings, service health, usage reports
7. **PnP Templates** — Apply and export provisioning templates
8. **Automation** — Scriptable JSON/CSV output for CI/CD pipelines

---

## Installation

```bash
# Install via npm (requires Node.js 18+)
npm install -g @pnp/cli-microsoft365

# Verify installation
m365 version
```

---

## Authentication

```bash
# Interactive login (browser-based)
m365 login

# Device code flow
m365 login --authType deviceCode

# App-only with certificate
m365 login --authType certificate --appId <app-id> --tenant <tenant-id> --certificateFile <path>

# App-only with secret
m365 login --authType secret --appId <app-id> --tenant <tenant-id> --secret <secret>

# Check login status
m365 status
```

---

## Quick Start

### SharePoint Site Operations

```bash
# List all sites
m365 spo site list --output json

# Create a communication site
m365 spo site add --type CommunicationSite --title "Company News" --url "https://contoso.sharepoint.com/sites/news"

# Get site details
m365 spo site get --url "https://contoso.sharepoint.com/sites/project-alpha"

# Create a list
m365 spo list add --title "Project Tasks" --baseTemplate GenericList --webUrl "https://contoso.sharepoint.com/sites/project-alpha"

# Add a list item
m365 spo listitem add --listTitle "Project Tasks" --webUrl "https://contoso.sharepoint.com/sites/project-alpha" --Title "Review documentation" --Status "In Progress"
```

### Teams Operations

```bash
# List all teams
m365 teams team list --output json

# Create a team
m365 teams team add --name "Project Alpha" --description "Project Alpha collaboration"

# List channels
m365 teams channel list --teamId <team-id>

# Create a channel
m365 teams channel add --teamId <team-id> --name "Design" --description "Design discussions"

# Send a message to a channel
m365 teams message send --teamId <team-id> --channelId <channel-id> --message "Deployment complete!"
```

### OneDrive Operations

```bash
# List files in root
m365 onedrive list --output json

# Upload a file
m365 file add --webUrl "https://contoso-my.sharepoint.com/personal/user_contoso_com" --folder "Documents" --path "./report.pdf"
```

### Group Management

```bash
# List Microsoft 365 groups
m365 entra m365group list --output json

# Create a group
m365 entra m365group add --displayName "Research Team" --mailNickname "research-team" --description "Research collaboration group"

# Add a member
m365 entra m365group user add --groupId <group-id> --userName user@contoso.com
```

---

## Workflows

### Workflow 1: Site Provisioning with PnP Template

```bash
# Export a template from an existing site
m365 spo site get-pnp-template --webUrl "https://contoso.sharepoint.com/sites/template-site" --output "template.xml"

# Apply template to a new site
m365 spo site add --type TeamSite --title "New Project" --alias "new-project"
m365 spo site set-pnp-template --webUrl "https://contoso.sharepoint.com/sites/new-project" --templatePath "template.xml"
```

### Workflow 2: Tenant Health Check

```bash
# Check service health
m365 tenant serviceannouncement health list --output json

# Get active issues
m365 tenant serviceannouncement issue list --output json

# View usage reports
m365 tenant report activeusercounts --period D30 --output json
```

### Workflow 3: Permission Audit

```bash
# List site permissions
m365 spo site list --output json | jq '.[].Url' | while read url; do
    echo "=== $url ==="
    m365 spo web roleassignment list --webUrl "$url" --output json
done

# List external users
m365 spo externaluser list --siteUrl "https://contoso.sharepoint.com/sites/project" --output json
```

### Workflow 4: Bulk Operations via Script

```bash
#!/bin/bash
# Bulk create Teams channels from CSV
while IFS=, read -r team_id channel_name description; do
    m365 teams channel add --teamId "$team_id" --name "$channel_name" --description "$description"
    echo "Created channel: $channel_name"
done < channels.csv
```

---

## Output Formats

The CLI supports multiple output formats for automation:

```bash
# JSON output (default for scripting)
m365 spo site list --output json

# CSV output
m365 spo site list --output csv

# Text output (human-readable)
m365 spo site list --output text

# Markdown table
m365 spo site list --output md

# Filter with JMESPath
m365 spo site list --output json --query "[?Template=='SITEPAGEPUBLISHING#0'].{Title:Title,Url:Url}"
```

---

## Command Reference

| Domain | Command Prefix | Examples |
|--------|---------------|----------|
| SharePoint | `m365 spo` | `spo site list`, `spo list add`, `spo page add` |
| Teams | `m365 teams` | `teams team list`, `teams channel add`, `teams message send` |
| OneDrive | `m365 onedrive` | `onedrive list` |
| Groups | `m365 entra m365group` | `m365group list`, `m365group add` |
| Power Platform | `m365 pp` | `pp solution list`, `pp flow list` |
| Tenant | `m365 tenant` | `tenant serviceannouncement health list` |
| File | `m365 file` | `file add`, `file list` |
| Login | `m365 login` | `login`, `logout`, `status` |

---

## Best Practices

1. **JSON output** — Use `--output json` for scripting and piping to `jq`
2. **JMESPath queries** — Use `--query` to filter results server-side
3. **Login persistence** — Login tokens persist across sessions; use `m365 status` to check
4. **Batch operations** — Script bulk operations with bash/PowerShell loops
5. **CI/CD** — Use app-only auth (certificate or secret) for automation pipelines
6. **Dry runs** — Test commands on a dev tenant before running on production

---

## Limitations

| Constraint | Impact |
|------------|--------|
| Node.js required | Requires Node.js 18+ runtime |
| Authentication | Some operations require admin consent |
| Rate limiting | Subject to Microsoft Graph API throttling |
| Cross-tenant | Operates on one tenant at a time |
| Power Platform | Power Platform commands require additional licensing |

---

## Reference Guides

- **references/sharepoint-commands.md** — Complete SharePoint CLI command reference
- **references/teams-commands.md** — Complete Teams CLI command reference
- **references/automation-recipes.md** — CI/CD and scripting patterns for M365 administration
