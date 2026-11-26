import telebot
import random
import os
from flask import Flask
from threading import Thread

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running!"

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Welcome! Send /otp to get your code.")

@bot.message_handler(commands=['otp'])
def otp(message):
    code = random.randint(100000, 999999)
    bot.reply_to(message, f"Your OTP is: {code}")

def run_bot():
    bot.infinity_polling()

if __name__ == "__main__":
    Thread(target=run_bot).start()
    app.run(host="0.0.0.0", port=10000)
