from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import yt_dlp, os, re
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TOKEN")

def is_instagram_url(url):
    return re.match(r'https?://(www\.)?instagram\.com/.+', url)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! لینک ویدیوی اینستاگرام را ارسال کنید.")

async def get_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    if not is_instagram_url(url):
        await update.message.reply_text("لینک معتبر نیست. دوباره تلاش کنید.")
        return

    video_file = "video.mp4"

    # پاک کردن فایل قبلی اگر وجود داشت
    if os.path.exists(video_file):
        try:
            os.remove(video_file)
        except Exception as e:
            await update.message.reply_text(f"خطا در پاک کردن فایل قبلی: {e}")
            return

    await update.message.reply_text("در حال دانلود ویدیو... لطفاً صبر کنید.")
    try:
        with yt_dlp.YoutubeDL({'format': 'best', 'outtmpl': video_file}) as ydl:
            ydl.download([url])
        await update.message.reply_video(video=open(video_file, "rb"))
        os.remove(video_file)
    except Exception as e:
        await update.message.reply_text(f"خطا در دانلود: {e}")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_link))
app.run_polling()