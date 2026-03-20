import json
import os
from datetime import datetime

EXPORT_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'export.json')


def export_to_json(articles: list) -> str:
    """Export article list to a JSON file and return the path."""
    os.makedirs(os.path.dirname(EXPORT_PATH), exist_ok=True)
    with open(EXPORT_PATH, 'w') as f:
        json.dump(articles, f, indent=2)
    return EXPORT_PATH


def format_date(date_str: str) -> str:
    """Convert SQLite datetime string to a readable format."""
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
        return dt.strftime("%b %d, %Y · %I:%M %p")
    except Exception:
        return date_str


TOPIC_COLORS = {
    "Technology": "#4a90e2",
    "Business":   "#27ae60",
    "Science":    "#8e44ad",
    "World":      "#e67e22",
}

TOPIC_ICONS = {
    "Technology": "💻",
    "Business":   "📈",
    "Science":    "🔬",
    "World":      "🌍",
}