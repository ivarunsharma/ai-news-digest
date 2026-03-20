import streamlit as st
import json
from src.database import init_db, save_article, get_articles, get_topics, get_total_count
from src.fetcher import fetch_all, fetch_article_text
from src.summarizer import summarize_article
from src.utils import export_to_json, format_date, TOPIC_COLORS, TOPIC_ICONS

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI News Digest",
    page_icon="📰",
    layout="wide"
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
.news-card {
    background: var(--background-color);
    border: 1px solid #e0e0e0;
    border-radius: 12px;
    padding: 1.2rem 1.4rem;
    margin-bottom: 1rem;
    border-left: 5px solid #4a90e2;
}
.topic-badge {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    margin-bottom: 8px;
}
.meta { font-size: 0.78rem; color: #888; margin-top: 8px; }
.summary-text { font-size: 0.95rem; line-height: 1.6; margin: 8px 0; }
</style>
""", unsafe_allow_html=True)

# ── Init DB ───────────────────────────────────────────────────────────────────
init_db()

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("📰 AI News Digest")
    st.caption("Powered by Claude Haiku")
    st.divider()

    st.subheader("Fetch new digest")
    topics = st.multiselect(
        "Select topics",
        ["Technology", "Business", "Science", "World"],
        default=["Technology", "Business"]
    )
    max_articles = st.slider("Articles per topic", 2, 8, 4)

    if st.button("Fetch & Summarize", type="primary", disabled=not topics):
        with st.spinner("Fetching articles..."):
            articles = fetch_all(topics, max_articles)

        if not articles:
            st.error("No articles found. Check your API keys.")
        else:
            progress = st.progress(0)
            status   = st.empty()
            total    = len(articles)

            for i, article in enumerate(articles):
                status.text(f"Summarizing {i+1}/{total}: {article['title'][:50]}...")
                text    = fetch_article_text(article["url"])
                summary = summarize_article(article["title"], text)
                save_article(
                    title   = article["title"],
                    url     = article["url"],
                    source  = article["source"],
                    topic   = article["topic"],
                    summary = summary
                )
                progress.progress((i + 1) / total)

            status.text("Done!")
            st.success(f"Saved {total} articles to your digest.")
            st.rerun()

    st.divider()

    # Stats
    total_saved = get_total_count()
    st.metric("Total articles saved", total_saved)

    st.divider()

    # Export
    if st.button("Export digest to JSON"):
        all_articles = get_articles(limit=200)
        path = export_to_json(all_articles)
        with open(path) as f:
            st.download_button(
                label="Download JSON",
                data=f.read(),
                file_name="news_digest.json",
                mime="application/json"
            )

# ── Main area ─────────────────────────────────────────────────────────────────
st.title("Today's AI News Digest")

# Topic filter tabs
saved_topics = get_topics()
selected_topic = st.selectbox("Filter by topic", saved_topics)

articles = get_articles(topic=selected_topic, limit=50)

if not articles:
    st.info("No articles yet. Use the sidebar to fetch your first digest!")
else:
    st.caption(f"Showing {len(articles)} articles")
    st.divider()

    # Render cards
    for article in articles:
        topic  = article["topic"]
        color  = TOPIC_COLORS.get(topic, "#888")
        icon   = TOPIC_ICONS.get(topic, "📄")

        st.markdown(f"""
        <div class="news-card" style="border-left-color: {color}">
            <span class="topic-badge" style="background:{color}22; color:{color}">
                {icon} {topic}
            </span>
            <div style="font-size:1.05rem; font-weight:600;">
                <a href="{article['url']}" target="_blank" style="text-decoration:none; color:inherit;">
                    {article['title']}
                </a>
            </div>
            <div class="summary-text">{article['summary']}</div>
            <div class="meta">{article['source']} · {format_date(article['fetched_at'])}</div>
        </div>
        """, unsafe_allow_html=True)