from telegram import Update, ParseMode, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import CallbackContext
import requests 
from time import sleep

def start(update: Update, context: CallbackContext):
    user = update.effective_user

    update.message.reply_text(
        f"""😂 Hey {user.first_name}!

Welcome to the **Ultimate Fun Bot** 🎉  
Here's what I can do for you:

🔥 Roast - I'll hit you with a savage insult.  
✨ Compliment - I'll make you feel special.  
🧩 Riddle - I'll test your brainpower.  
🤯 Useless Fact - Random trivia you never needed but now know.  

Just pick one of the buttons below and let's have some fun! 😏""",
        parse_mode="Markdown",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton("🔥 Roast"), KeyboardButton("✨ Compliment")],
                [KeyboardButton("🧩 Riddle"), KeyboardButton("🤯 Useless Fact")]
            ],
            resize_keyboard=True
        )
    )

def roast(update: Update, context: CallbackContext):
    url = "https://evilinsult.com/generate_insult.php?lang=en&type=json"
    response = requests.get(url)
    data = response.json()
    insult = data["insult"]

    update.message.reply_text(insult)

def useless(update: Update, context: CallbackContext):
    url = 'https://uselessfacts.jsph.pl/random.json?language=en'
    response = requests.get(url)
    data = response.json()

    fact = data['text']

    update.message.reply_text(f'{fact}')

def compliment(update: Update, context: CallbackContext):
    url = "https://complimentr.com/api"
    response = requests.get(url)

    if response.status_code == 200:
        try:
            data = response.json()
            compliment = data.get("compliment")
            update.message.reply_text(f"✨ {compliment}")
        except ValueError:
            update.message.reply_text("😅 Couldn't read the compliment data right now.")
    else:
        update.message.reply_text("⚠️ Compliment service is unavailable right now.")


def riddle(update: Update, context: CallbackContext):
    url = 'https://riddles-api.vercel.app/random'
    response = requests.get(url)
    data = response.json()

    riddle = data['riddle']
    answer = data['answer']

    
    update.message.reply_text(f"The riddle: {riddle}\n\nI'll give you 30s to think... ⏳")

    sleep(30)

    update.message.reply_text(
        f'Answer: <span class="tg-spoiler">{answer}</span>',
        parse_mode='HTML'
    )
