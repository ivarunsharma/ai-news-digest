# AI News Digest

A smart news dashboard that fetches top headlines, summarizes them using Claude AI, and stores your reading history — all in a clean Streamlit web interface.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0-red)
![Claude](https://img.shields.io/badge/Claude-Haiku-purple)
![License](https://img.shields.io/badge/License-MIT-green)

## Features

- Fetch live headlines from BBC RSS feeds and NewsAPI
- AI-powered 2-sentence summaries using Claude Haiku
- Filter articles by topic (Technology, Business, Science, World)
- SQLite database stores full digest history
- Export your digest to JSON
- Clean card-based dashboard UI

## Project Structure

    ai-news-digest/
    ├── app.py
    ├── requirements.txt
    ├── .env
    ├── .gitignore
    ├── README.md
    ├── LICENSE
    ├── data/
    │   └── digest.db
    └── src/
        ├── __init__.py
        ├── fetcher.py
        ├── summarizer.py
        ├── database.py
        └── utils.py

## Setup

### 1. Clone the repo

    git clone https://github.com/ivarunsharma/ai-news-digest.git
    cd ai-news-digest

### 2. Create and activate virtual environment

    python3 -m venv venv
    source venv/bin/activate

### 3. Install dependencies

    pip install -r requirements.txt

### 4. Get your API keys

You need two free API keys:

- **Anthropic API** — sign up at https://console.anthropic.com
- **NewsAPI** — sign up at https://newsapi.org (free, 100 requests/day)

### 5. Create your .env file

    ANTHROPIC_API_KEY=your-anthropic-key-here
    NEWS_API_KEY=your-newsapi-key-here

### 6. Run the app

    streamlit run app.py

Open http://localhost:8501 in your browser.

## How It Works

1. Pick topics and article count in the sidebar
2. Click **Fetch & Summarize** — app fetches headlines from BBC RSS and NewsAPI
3. Each article's full text is scraped and sent to Claude Haiku
4. Claude returns a clean 2-sentence summary
5. Everything is saved to SQLite for future reference
6. Filter by topic, read summaries, click through to full articles
7. Export your entire digest as JSON anytime

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.13 | Core language |
| Streamlit | Web UI |
| Anthropic Claude Haiku | AI summarization |
| NewsAPI | Live headlines |
| feedparser | RSS feed parsing |
| newspaper3k | Article text scraping |
| SQLite | Local data storage |
| python-dotenv | Environment variables |

## License

MIT — see [LICENSE](LICENSE) for details.