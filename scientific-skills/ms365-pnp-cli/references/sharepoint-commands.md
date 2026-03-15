# CLI for Microsoft 365 — SharePoint Commands Reference

## Site Commands

```bash
# List all sites
m365 spo site list --output json

# Get site details
m365 spo site get --url "https://contoso.sharepoint.com/sites/project"

# Create communication site
m365 spo site add --type CommunicationSite --title "Company News" --url "https://contoso.sharepoint.com/sites/news"

# Create team site
m365 spo site add --type TeamSite --title "Project Alpha" --alias "project-alpha"

# Delete site
m365 spo site remove --url "https://contoso.sharepoint.com/sites/old-project" --confirm

# Set site properties
m365 spo site set --url "https://contoso.sharepoint.com/sites/project" --title "Updated Title"
```

## List Commands

```bash
# List all lists on a site
m365 spo list list --webUrl "https://contoso.sharepoint.com/sites/project" --output json

# Create a list
m365 spo list add --title "Tasks" --baseTemplate GenericList --webUrl "https://contoso.sharepoint.com/sites/project"

# Add a field/column
m365 spo field add --webUrl "https://contoso.sharepoint.com/sites/project" --listTitle "Tasks" --xml '<Field Type="Choice" DisplayName="Status"><CHOICES><CHOICE>Active</CHOICE><CHOICE>Done</CHOICE></CHOICES></Field>'

# Add a list item
m365 spo listitem add --listTitle "Tasks" --webUrl "https://contoso.sharepoint.com/sites/project" --Title "Review docs"

# List items
m365 spo listitem list --listTitle "Tasks" --webUrl "https://contoso.sharepoint.com/sites/project" --output json

# Update item
m365 spo listitem set --listTitle "Tasks" --id 1 --webUrl "https://contoso.sharepoint.com/sites/project" --Status "Done"
```

## Page Commands

```bash
# List pages
m365 spo page list --webUrl "https://contoso.sharepoint.com/sites/project" --output json

# Create a page
m365 spo page add --name "welcome.aspx" --webUrl "https://contoso.sharepoint.com/sites/project" --title "Welcome"

# Add a text section
m365 spo page text add --webUrl "https://contoso.sharepoint.com/sites/project" --pageName "welcome.aspx" --text "Hello World"
```

## Permission Commands

```bash
# List site permissions
m365 spo web roleassignment list --webUrl "https://contoso.sharepoint.com/sites/project" --output json

# List external users
m365 spo externaluser list --siteUrl "https://contoso.sharepoint.com/sites/project"
```

## PnP Provisioning

```bash
# Export template from site
m365 spo site get-pnp-template --webUrl "https://contoso.sharepoint.com/sites/template" --output "template.xml"

# Apply template to site
m365 spo site set-pnp-template --webUrl "https://contoso.sharepoint.com/sites/new-site" --templatePath "template.xml"
```
