import requests

# Yaha apna NAYA token daalna hai, purana wala nahi
BOT_TOKEN = "9160388609:AAG6Kkox1s4p8Kgcgotbw6qcKWLYVh8fZp8
CHAT_ID = "7965905390"

def send_msg(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHAT_ID, "text": text})

send_msg("Hello Amit! Tumhara Trending Bot chalu ho gaya!")
