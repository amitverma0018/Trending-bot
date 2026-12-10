import requests

# Yaha apna NAYA token daalna hai, purana wala nahi
BOT_TOKEN = "APNA_NAYA_TOKEN_YAHA_DALO"
CHAT_ID = "APNA_CHAT_ID"

def send_msg(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHAT_ID, "text": text})

send_msg("Hello Amit! Tumhara Trending Bot chalu ho gaya!")
