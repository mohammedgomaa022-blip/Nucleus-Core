import os
import asyncio
import nest_asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# تفعيل دعم الأكواد المتداخلة للمنصات السحابية
nest_asyncio.apply()

# سيتم جلب التوكن من إعدادات المنصة لاحقاً
TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name
    await update.message.reply_text(
        f"🚀 تم تفعيل النواة (Nucleus) بنجاح!\n\n"
        f"أهلاً بك يا قائد {user_name}.\n"
        f"أنا أعمل الآن من البيئة الجديدة وجاهز لتطوير المشروع."
    )

async def main():
    if not TOKEN:
        print("خطأ: لم يتم العثور على BOT_TOKEN.")
        return
    
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    
    print("Nucleus is online...")
    await app.run_polling()

if __name__ == '__main__':
    asyncio.run(main())
