import sys
import time

from bot.utils.base import *
from bot.lowest.rebot import *
from bot.utils.logger import *

# Some big funcs and dinamic data handler (pending, linked, notif) and event new attending

pending = {}
linked = {}
editing_notifications = {}

def check_and_get_User(message):
    chat_id = message.chat.id

    if not linked.get(chat_id):
        logErr(f"USER chat_id = {chat_id} ISN'T LOGGED IN")
        bot.send_message(chat_id, "To use this func you must link your account at first")
        return None, None

    user = get_user(chat_id)

    return chat_id, user

def another_check(message):
    chat_id = message.chat.id    
    if linked.get(chat_id):
            logErr(f"USER chat_id = {chat_id} IS ALREADY LOGGED IN")
            bot.send_message(chat_id, "You are already logged in!")
            return None
    
    return chat_id

def load_all_linked():
    linked_users = get_linked_users()
    for user in linked_users:
        linked[user.tg_chat_id] = True
        logScs(f"LOADED {user.username} - {user.tg_chat_id}")
    logMsg(f"LOADED {len(linked_users)} LINKED USER(S)")

def send_linked_on():
    linked_users = get_linked_users()
    if not linked_users:
        logMsg("THERE ARE NO LINKED USERS TO SEND THIS MESSAGE TO")
    for user in linked_users:
        logMsg(f"SENDING START MESSAGE TO USER : {user.tg_chat_id} ...")
        try:
            bot.send_message(user.tg_chat_id, "✅ Bot is now availible! Hurry up if you want to do smth!")
            logScs(f"START MESSAGE SENT TO USER : {user.tg_chat_id}")
        except Exception as e:
            logErr(f"FAILED SENDING START MESSAGE TO USER : {user.tg_chat_id}")

def send_linked_shutdown(signum, frame):
    linked_users = get_linked_users()
    if not linked_users:
        logMsg("THERE ARE NO LINKED USERS TO SEND THIS MESSAGE TO")
    for user in linked_users:
        logMsg(f"SENDING SHUTDOWN MESSAGE TO USER : {user.tg_chat_id} ...")
        try:
            bot.send_message(user.tg_chat_id, "🔴 Bot is shutting down... Sorry :-(")
            logScs(f"SHUTDOWN MESSAGE SENT TO USER : {user.tg_chat_id}")
        except:
            pass

    sys.exit(0)

