
import os
import feedparser
import requests

# Telegram configuration
TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

# Job skills to search for
SKILLS = [
    "react",
    "laravel",
    "php",
    "node",
    "mongodb",
    "javascript",
    "full stack",
    "fullstack",
    "frontend",
    "backend",
    "next.js",
    "typescript",
    "python",
    "web developer"
]

# Excluded job requirements
BLOCK = [
    "united states only",
    "us only",
    "usa only",
    "senior",
    "lead"
]

# Job RSS feeds
JOB_FEEDS = [
    "https://himalayas.app/jobs/rss",
]

# Technology news RSS feeds
NEWS_FEEDS = [
    "https://laravel-news.com/feed",
    "https://react.dev/rss.xml",
]


def send(text):
    response = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={
            "chat_id": CHAT_ID,
            "text": text[:4000],
            "disable_web_page_preview": True
        },
        timeout=30,
    )

    response.raise_for_status()


def score(entry):
    text = (
        entry.get("title", "") + " " +
        entry.get("summary", "")
    ).lower()

    if any(blocked in text for blocked in BLOCK):
        return 0

    return sum(1 for skill in SKILLS if skill in text)


def jobs():
    found = []

    for url in JOB_FEEDS:
        feed = feedparser.parse(url)

        for entry in feed.entries:
            job_score = score(entry)

            if job_score >= 2:
                found.append((
                    job_score,
                    entry.get("title", "Untitled job"),
                    entry.get("link", "")
                ))

    found.sort(key=lambda x: x[0], reverse=True)

    return found[:10]


def news():
    items = []

    for url in NEWS_FEEDS:
        feed = feedparser.parse(url)

        for entry in feed.entries[:3]:
            items.append((
                entry.get("title", "Untitled news"),
                entry.get("link", "")
            ))

    return items


if __name__ == "__main__":

    # Collect jobs
    j = jobs()

    msg = "💼 JOBS FOR YOU TODAY:\n\n"

    if j:
        msg += "\n\n".join(
            f"⭐ Score: {s}\n{title}\n{link}"
            for s, title, link in j
        )
    else:
        msg += "No good matches today."

    send(msg)

    # Collect technology news
    n = news()

    if n:
        news_msg = "📰 TECH NEWS:\n\n"

        news_msg += "\n\n".join(
            f"{title}\n{link}"
            for title, link in n
        )

        send(news_msg)

    print("JobScout completed successfully!")
