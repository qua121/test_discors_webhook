import os
import json
import requests
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
# System environment variables take precedence over .env file
env_path = Path('.env')
if env_path.exists():
    load_dotenv(dotenv_path=env_path, override=False)

# Load configuration from .config file
config_path = Path('.config')
if not config_path.exists():
    raise FileNotFoundError(
        "Configuration file '.config' not found. "
        "Please copy 'example.config' to '.config' and edit it."
    )

with open(config_path, 'r', encoding='utf-8') as f:
    config = json.load(f)

# Get Discord webhook URL from environment variables
# Prioritizes system environment variables over .env file
webhook_url = os.getenv('DISCORD_WEBHOOK_URL')
channel_url = os.getenv('DISCORD_CHANNEL_URL')

if not webhook_url:
    raise ValueError(
        "DISCORD_WEBHOOK_URL is not set. "
        "Please set it as a system environment variable or in the .env file."
    )

# Build fields from config
fields = []
for link in config['links']:
    fields.append({
        "name": link['name'],
        "value": link['url'],
        "inline": False
    })

# Build payload
payload = {
    "content": channel_url,
    "username": config['username'],
    "embeds": [
        {
            "title": config['embed']['title'],
            "description": config['embed']['description'],
            "color": config['embed']['color'],
            "fields": fields
        }
    ]
}

# Send request to Discord webhook
response = requests.post(webhook_url, json=payload)

# Display results
print(f"Status Code: {response.status_code}")

if response.status_code == 204:
    print("Message sent successfully!")
elif response.status_code == 404:
    print("Error: Webhook not found (may have been deleted)")
elif response.status_code == 400:
    print("Error: Bad request (check payload format)")
    print(f"Response: {response.text}")
else:
    print(f"Error: Unexpected status code {response.status_code}")
    print(f"Response: {response.text}")