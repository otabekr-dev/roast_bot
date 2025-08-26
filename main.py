from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

from config import TOKEN
import handlers

def main() -> None:
    updater = Updater(TOKEN)

    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler('start', handlers.start))

    dispatcher.add_handler(MessageHandler(Filters.text('🔥 Roast'), handlers.roast))
    dispatcher.add_handler(MessageHandler(Filters.text('🤯 Useless Fact'), handlers.useless))
    dispatcher.add_handler(MessageHandler(Filters.text('✨ Compliment'), handlers.compliment))
    dispatcher.add_handler(MessageHandler(Filters.text('🧩 Riddle'), handlers.riddle))

    updater.start_polling()
    updater.idle()

main()