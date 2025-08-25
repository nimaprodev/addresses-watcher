import os
import json
import requests
from typing import Dict, List
import yaml
import hashlib
from rich.console import Console

console = Console()

def sha(data: dict) -> str:
    return hashlib.sha1(json.dumps(data, sort_keys=True).encode()).hexdigest()[:10]

def load_addresses(path: str = "addresses.yaml") -> Dict[str, List[str]]:
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    return {k: (v or []) for k, v in data.items()}

def send_telegram_message(message: str):
    bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
    chat_ids = os.getenv('TELEGRAM_CHAT_IDS', '').split(',')

    if not bot_token or not chat_ids:
        console.print("[red]Telegram bot token or chat IDs not set in .env file[/]")
        return

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    for chat_id in chat_ids:
        payload = {
            "chat_id": chat_id.strip(),
            "text": message,
            "parse_mode": "Markdown"
        }

        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            console.print(f"[green]Message sent successfully to chat ID: {chat_id.strip()}[/]")
        except Exception as e:
            console.print(f"[red]Error sending Telegram message to chat ID {chat_id.strip()}: {e}[/]")
