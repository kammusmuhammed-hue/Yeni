# Bot kodu (TikTok + VDS menü)
import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8757525298:AAH20euaC2SLp5lk5Fib0izrEDa-ygQh3y8"
ADMIN = "@marleybrad"
TIKTOK_URL = "https://vt.tiktok.com/ZSug9ddL5/"
VIDEO_FILE = "video.mp4"

def indir():
    try:
        api = f"https://tikwm.com/api/?url={TIKTOK_URL}"
        r = requests.get(api).json()
        video_url = r["data"]["play"]
        video = requests.get(video_url).content
        with open(VIDEO_FILE, "wb") as f:
            f.write(video)
        print("Video indirildi ✅")
    except:
        print("Video indirilemedi ❌")

indir()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    buttons = [
        [InlineKeyboardButton("💻 VDS Paketleri", callback_data="vds")],
        [InlineKeyboardButton("👤 Admin", callback_data="admin")],
        [InlineKeyboardButton("ℹ️ Hakkımda", callback_data="hakkimda")]
    ]
    await update.message.reply_video(
        video=open(VIDEO_FILE, "rb"),
        caption=f"Hoşgeldiniz {user.first_name}",
        reply_markup=InlineKeyboardMarkup(buttons)
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    if data == "vds":
        buttons = [
            [InlineKeyboardButton("1 Aylık VDS - 99 TL", callback_data="vds1")],
            [InlineKeyboardButton("2 Aylık VDS - 149 TL", callback_data="vds2")],
            [InlineKeyboardButton("🔙 Geri", callback_data="geri_main")]
        ]
        await query.edit_message_caption("VDS Paketleri:", reply_markup=InlineKeyboardMarkup(buttons))
    elif data in ["vds1", "vds2"]:
        await query.edit_message_caption(
            f"Satın almak için {ADMIN}",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Geri", callback_data="vds")]])
        )
    elif data == "admin":
        await query.edit_message_caption(
            f"Admin: {ADMIN}",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Geri", callback_data="geri_main")]])
        )
    elif data == "hakkimda":
        await query.edit_message_caption(
            "BOT GELİŞTİRME AŞAMASINDADIR.",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Geri", callback_data="geri_main")]])
        )
    elif data == "geri_main":
        buttons = [
            [InlineKeyboardButton("💻 VDS Paketleri", callback_data="vds")],
            [InlineKeyboardButton("👤 Admin", callback_data="admin")],
            [InlineKeyboardButton("ℹ️ Hakkımda", callback_data="hakkimda")]
        ]
        await query.edit_message_caption("Ana Menü", reply_markup=InlineKeyboardMarkup(buttons))

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
print("Bot aktif 🚀")
app.run_polling()