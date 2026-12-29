from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes

# ==========================================
# የእርስዎ መረጃዎች (BOT_TOKEN እና VIDEO_FILE_ID ብቻ ይሙሉ)
# ==========================================
BOT_TOKEN = "9267498824:AAHOHWOLmf-hv3NCaDaYdqkAe144nali-ws"
ADMIN_ID = 8103754666
TELEBIRR_NUMBER = "0902411357"
TELEBIRR_NAME = "መልካም ታድስ"
VIDEO_FILE_ID = "የቪዲዮውን_FILE_ID_እዚህ_ያስገቡ"
# ==========================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🎬 ቪዲዮውን ለማየት ይክፈሉ (500 ብር)", callback_data="pay_info")]]
    await update.message.reply_text(
        "እንኳን ደህና መጡ! ልዩ ቪዲዮውን ለማየት ከታች ያለውን ቁልፍ ይጫኑ።",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def show_payment_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    text = (
        f"💳 **የክፍያ መረጃ (ቴሌብር)**\n\n"
        f"📱 ስልክ ቁጥር፡ `{TELEBIRR_NUMBER}`\n"
        f"👤 ስም፡ {TELEBIRR_NAME}\n"
        f"💰 መጠን፡ 500 ብር\n\n"
        f"📌 ክፍያውን እንደፈጸሙ የደረሰኙን ፎቶ (Screenshot) እዚህ ጋር ይላኩ።"
    )
    await query.message.reply_text(text, parse_mode="Markdown")

async def handle_receipt(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    photo = update.message.photo[-1].file_id
    keyboard = [[
        InlineKeyboardButton("✅ ፍቀድ (Approve)", callback_data=f"approve_{user.id}"),
        InlineKeyboardButton("❌ ሰርዝ (Reject)", callback_data=f"reject_{user.id}")
    ]]
    await context.bot.send_photo(
        chat_id=ADMIN_ID,
        photo=photo,
        caption=f"አዲስ የክፍያ ደረሰኝ ከ፡ {user.first_name} (ID: {user.id})",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )
    await update.message.reply_text("⏳ ደረሰኝዎ ደርሶናል! እየተረጋገጠ ስለሆነ ትንሽ ይጠብቁ...")

async def admin_decision(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    action, user_id = query.data.split("_")
    user_id = int(user_id)

    if action == "approve":
        await context.bot.send_video(
            chat_id=user_id,
            video=VIDEO_FILE_ID,
            caption="✅ ክፍያዎ ተረጋግጧል! መልካም እይታ።",
            protect_content=True
        )
        await query.edit_message_caption(caption="✅ ተፈቅዷል - ቪዲዮው ተልኳል።")
    else:
        await context.bot.send_message(chat_id=user_id, text="❌ የላኩት ደረሰኝ ትክክል አይደለም። እባክዎ ትክክለኛውን ደረሰኝ ይላኩ።")
        await query.edit_message_caption(caption="❌ ተሰርዟል።")

# ቪዲዮ ለቦቱ ሲልኩ FILE_ID የሚያሳይዎት ክፍል
async def get_video_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id == ADMIN_ID and update.message.video:
        file_id = update.message.video.file_id
        await update.message.reply_text(f"የቪዲዮው FILE_ID ይህ ነው፦\n\n`{file_id}`", parse_mode="Markdown")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(show_payment_info, pattern="^pay_info$"))
    app.add_handler(MessageHandler(filters.PHOTO, handle_receipt))
    app.add_handler(MessageHandler(filters.VIDEO, get_video_id))
    app.add_handler(CallbackQueryHandler(admin_decision, pattern="^(approve|reject)_"))
    app.run_polling()

if __name__ == "__main__":
    main()
