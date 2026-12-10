import requests, xml.etree.ElementTree as ET, time, os
from flask import Flask

app = Flask(__name__)
BOT_TOKEN = "APNA_NAYA_TOKEN"
CHAT_ID = "APNI_ID"

def send_msg(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHAT_ID, "text": text})

@app.route("/")
def home():
    return "Bot Chal Raha Hai!"

def job():
    url = "https://news.google.com/rss/search?q=trending+India&hl=hi&gl=IN&ceid=IN:hi"
    data = requests.get(url).text
    root = ET.fromstring(data)
    msg = "🔥 Aaj ki Top 5 Trending News:\n\n"
    for item in root.findall(".//item")[:5]:
        msg += f"👉 {item.find('title').text}\n\n"
    send_msg(msg)

job()
app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
