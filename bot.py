import os
from google import genai
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# 1. ከ BotFather ያገኙትን የTelegram Token እዚህ ያስገቡ
TELEGRAM_TOKEN = "9267498824:AAHOHWOLmf-hv3NCaDaYdqkAe144nali-ws"

# 2. ከ Google AI Studio ያገኙትን የGemini API Key እዚህ ያስገቡ
GEMINI_API_KEY = "AQ.Ab8RN6KV17JpS-4sfA34JpeSbJDiZEJ5ijBRPTdts6pt_jL2PA"

# Gemini AIን ማስጀመር
client = genai.Client(api_key=GEMINI_API_KEY)

# ተጠቃሚው /start ሲል የሚመልሰው መልእክት
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ሰላም! እኔ የAI ቦት ነኝ። የፈለጉትን ጥያቄ ይጠይቁኝ!")

# ተጠቃሚው የሚጠይቀውን ጥያቄ ወደ AI ልኮ መልሱን የሚመልስ
async def ai_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    
    # ጥያቄውን ወደ Gemini AI መላክ
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_text,
    )
    
    # የAIውን መልስ ለተጠቃሚው መላክ
    await update.message.reply_text(response.text)

if __name__ == '__main__':
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, ai_reply))
    
    print("የAI ቦቱ ስራ ጀምሯል...")
    app.run_polling()
