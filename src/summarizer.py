import os
import anthropic
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))


def summarize_article(title: str, text: str) -> str:
    """
    Summarize a news article using Claude Haiku.
    Returns a 2-sentence summary.
    Falls back to title-only summary if text is empty.
    """
    if not text.strip():
        return "Full article text could not be retrieved. Visit the link to read more."

    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    prompt = f"""You are a news summarizer. Summarize the following article in exactly 2 clear sentences.
Be factual, neutral, and concise. Do not editorialize.

Article title: {title}

Article text:
{text}"""

    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=150,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text.strip()