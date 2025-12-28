from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from datetime import datetime, time

TOKEN = "Token dari Telegram"

# CEK APAKAH BOT AKTIF (18.00 - 07.00 WIB)
def is_bot_active():
    now = datetime.now().time()
    start_time = time(18, 0)  # 18:00
    end_time = time(7, 0)    # 07:00

    return now >= start_time or now <= end_time

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Halo 👋\n"
        "Selamat datang di *Imajinasi IoT*.\n\n"
        "Kami melayani pemesanan alat IoT custom.\n"
        "Silakan jelaskan kebutuhan Anda 🙏",
        parse_mode="Markdown"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # JIKA DI LUAR JAM AKTIF → KIRIM PESAN OFFLINE
    if not is_bot_active():
        await update.message.reply_text(
            "⏰ *Admin sedang offline*\n\n"
            "Admin akan *online kembali pukul 07.00 WIB*.\n\n"
            "Saat ini Anda akan *dilayani oleh asisten otomatis* 🤖\n"
            "Silakan tuliskan kebutuhan alat IoT Anda 🙏",
            parse_mode="Markdown"
        )
        return

    # JIKA DI DALAM JAM AKTIF → BOT AUTO BALAS
    text = update.message.text.lower()

    if "harga" in text:
        reply = "Harga alat IoT menyesuaikan kebutuhan. Bisa dijelaskan mau dipakai untuk apa?"
    elif "alat otomatis" in text:
        reply = (
            "Kami menyediakan alat otomatis berbasis IoT.\n"
            "Apakah untuk *Smart City*, *Smart Farming*, *Smart Home*, "
            "atau kebutuhan otomatisasi lainnya?"
        )
    elif "pesan" in text or "order" in text:
        reply = (
            "Baik 👍\n"
            "Mohon kirim:\n"
            "- Nama\n"
            "- Lokasi\n"
            "- Kebutuhan alat IoT"
        )
    else:
        reply = (
            "Terima kasih sudah menghubungi *Imajinasi IoT* 🙏\n"
            "Silakan jelaskan kebutuhan alat IoT Anda.\n"
            "Admin akan melanjutkan detailnya."
        )

    await update.message.reply_text(reply, parse_mode="Markdown")

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot Imajinasi IoT AKTIF (18.00–07.00 WIB) 🚀")
    app.run_polling(
        close_loop=False,
        stop_signals=None
    )

if __name__ == "__main__":
    main()
