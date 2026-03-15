"""
Send an email via Microsoft Graph API.
Usage: python send_email.py

Before running, set these environment variables:
    export MS365_TENANT_ID="your-tenant-id"
    export MS365_CLIENT_ID="your-client-id"
    export MS365_CLIENT_SECRET="your-client-secret"
"""

import os
import msal
import requests

# --- Configuration ---
TENANT_ID = os.environ.get("MS365_TENANT_ID")
CLIENT_ID = os.environ.get("MS365_CLIENT_ID")
CLIENT_SECRET = os.environ.get("MS365_CLIENT_SECRET")

TO = "jamal.kingmaster@gmail.com"
SUBJECT = "Hi"
BODY = "Hi!"

# --- Authenticate ---
if not all([TENANT_ID, CLIENT_ID, CLIENT_SECRET]):
    print("ERROR: Set MS365_TENANT_ID, MS365_CLIENT_ID, and MS365_CLIENT_SECRET environment variables.")
    exit(1)

app = msal.ConfidentialClientApplication(
    client_id=CLIENT_ID,
    client_credential=CLIENT_SECRET,
    authority=f"https://login.microsoftonline.com/{TENANT_ID}"
)
token = app.acquire_token_for_client(scopes=["https://graph.microsoft.com/.default"])

if "access_token" not in token:
    print(f"Auth failed: {token.get('error_description', 'Unknown error')}")
    exit(1)

headers = {
    "Authorization": f"Bearer {token['access_token']}",
    "Content-Type": "application/json"
}

# --- Send Email ---
email = {
    "message": {
        "subject": SUBJECT,
        "body": {"contentType": "Text", "content": BODY},
        "toRecipients": [{"emailAddress": {"address": TO}}]
    },
    "saveToSentItems": True
}

response = requests.post(
    "https://graph.microsoft.com/v1.0/me/sendMail",
    headers=headers,
    json=email
)

if response.status_code == 202:
    print(f"Email sent to {TO}!")
else:
    print(f"Failed ({response.status_code}): {response.text}")
