# ==========================================
# FXStreet GOLD News Telegram Bot
# Sends only GOLD related news
# ==========================================


# pip install requests beautifulsoup4

import requests
import time
from bs4 import BeautifulSoup

# ========= TELEGRAM SETTINGS =========
BOT_TOKEN = "8253049821:AAFvjW1ifComH0q0dxIDTBkB8wivtIxp7qo"
CHAT_ID = "-1002154231014"

# ========= FXSTREET GOLD NEWS URL =========
URL = "https://www.fxstreet.com/markets/commodities/metals/gold"

# ========= SENT NEWS STORAGE =========
sent_news = set()

# ========= SEND TELEGRAM =========
def send_telegram(message):
    api = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }

    requests.post(api, data=payload)

# ========= GET GOLD NEWS =========
def get_gold_news():
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(URL, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")

    news_list = []

    # FXStreet headlines
    articles = soup.find_all("a")

    for article in articles:
        title = article.get_text(strip=True)
        link = article.get("href")

        if not title or not link:
            continue

        # Filter GOLD related news
        keywords = [
            "gold",
            "xauusd",
            "fed",
            "dollar",
            "treasury",
            "inflation",
            "powell"
        ]

        if any(word.lower() in title.lower() for word in keywords):

            if link.startswith("/"):
                link = "https://www.fxstreet.com" + link

            news_list.append((title, link))

    return news_list

# ========= MAIN LOOP =========
print("Gold News Bot Started...")

while True:
    try:
        news = get_gold_news()

        for title, link in news:

            if link not in sent_news:

                msg = (
                    "🟡 <b>GOLD NEWS ALERT</b>\n\n"
                    f"{title}\n\n"
                    f"{link}"
                )

                send_telegram(msg)

                print("Sent:", title)

                sent_news.add(link)

        # Check every 5 minutes
        time.sleep(300)

    except Exception as e:
        print("Error:", e)
        time.sleep(60)