import os
import threading
from flask import Flask
import telebot
from google import genai

BOT_TOKEN = 9267498824:AAHOHWOLmf-hv3NCaDaYdqkAe144nali-ws)
GEMINI_API_KEY = AQ.Ab8RN6IwWQUHkJ4uFvOd8epZL5Ma2XhYW3DZAs28drUctnstug)

bot = telebot.TeleBot(BOT_TOKEN)
client = genai.Client(api_key=GEMINI_API_KEY)

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running 24/7!"

def run_web():
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        bot.send_chat_action(message.chat.id, 'typing')
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=message.text
        )
        bot.reply_to(message, response.text)
    except Exception as e:
        bot.reply_to(message, "ይቅርታ፣ ትንሽ ችግር ተፈጥሯል። እባክዎ እንደገና ይሞክሩ።")

if __name__ == "__main__":
    threading.Thread(target=run_web).start()
    bot.infinity_polling()
