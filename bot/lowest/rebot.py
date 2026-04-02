import telebot
from telebot import types
from bot.lowest.config import *

bot = telebot.TeleBot(BOT_TOKEN)

# commands = [
#     types.BotCommand("help", "Show basic functions"),
#     types.BotCommand("adv_help", "Show more functions"),
#     types.BotCommand("notifications", "Command your notifications"),
#     types.BotCommand("account", "See info about linked account"),
#     types.BotCommand("wishes", "See info about wishes"),
#     types.BotCommand("unlink", "Unlink currently linked account"),
# ]