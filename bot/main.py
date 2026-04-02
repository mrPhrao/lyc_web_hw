import sys
import os
import django
from datetime import timedelta

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from loginapp.models import User
from django.utils import timezone

from bot.utils.check_get import *
from bot.utils.big_text import *
from bot.utils.base import *
from bot.utils.notif_control import start_workers, fetch_and_queue_notifications

import signal
import threading

# Main bot file (launch it to run bot)

load_all_linked()

@bot.message_handler(commands=['start'])
def send_welcome(message):
    text = start_text(message)

    logMsg('CALLED')
    bot.send_message(message.chat.id, text)


@bot.message_handler(commands=['help'])
def send_help(message):
    text = help_text()

    logMsg('CALLED')
    bot.send_message(message.chat.id, text)

@bot.message_handler(commands=['adv_help'])
def send_adv_help(message):
    chat_id, user = check_and_get_User(message)
    if not user:
        return
    text = adv_help_text()

    logMsg('CALLED')
    bot.send_message(chat_id, text)

@bot.message_handler(commands=['events_help'])
def send_events_help(message):
    chat_id, user = check_and_get_User(message)
    if not user:
        return
    text = event_help_text()

    logMsg("CALLED")
    bot.send_message(chat_id, text)    

@bot.message_handler(commands=['followers'])
def send_followers(message):
    logMsg("CALLED")

    chat_id, user = check_and_get_User(message)
    if not user:
        return
    text = followers_text(get_followers(user))
    logScs("DATA COLLECTED")
    bot.send_message(chat_id, text)


@bot.message_handler(commands=['following'])
def send_followings(message):
    logMsg("CALLED")

    chat_id, user = check_and_get_User(message)
    if not user:
        return
    text = followings_text(get_followings(user))
    logScs("DATA COLLECTED")
    bot.send_message(chat_id, text)


@bot.message_handler(commands=['account'])
def send_account(message):
    logMsg("CALLED")

    chat_id, user = check_and_get_User(message)
    if not user:
        return
    text = account_text(get_account(user))
    logScs("DATA COLLECTED")
    bot.send_message(chat_id, text)

@bot.message_handler(commands=['wishes'])
def send_wishes(message):
    logMsg("CALLED")

    chat_id, user = check_and_get_User(message)
    if not user:
        return
    text = wishes_text(get_wishes(user))
    logScs("DATA COLLECTED")
    bot.send_message(chat_id, text)

@bot.message_handler(commands=['unlink'])
def seng_unlink(message):
    logMsg("CALLED")

    chat_id, user = check_and_get_User(message)
    if not user:
        return
    unlink(user)
    bot.send_message(chat_id, "Unlinked Succesfully")


@bot.message_handler(commands=['link'])
def start_link(message):
    chat_id = another_check(message)
    if not chat_id:
        return

    pending[chat_id] = {'state':'waiting_username','username':None}
    logMsg('CALLED')
    bot.send_message(chat_id, 'Please enter your username from website')

@bot.message_handler(commands=['events'])
def send_events(message):
    logMsg("CALLED")

    chat_id, user = check_and_get_User(message)
    if not user:
        return

    master_events, participate_events = get_events(user)
    text = events_text(master_events, participate_events)
    bot.send_message(chat_id, text)

@bot.message_handler(commands=['accept'])
def send_accept(message):
    master_chat_id, master = check_and_get_User(message)
    if not master:
        return

    parts = message.text.split()
    # check if user is stupid 
    if len(parts) != 3:
        bot.send_message(master_chat_id, "Usage: /accept <event_id> <username>")
        return
    
    try:
        event_id = int(parts[1])
        event = Event.objects.get(id=event_id)
    except (ValueError, Event.DoesNotExist):
        bot.send_message(master_chat_id, "Event not found")
        return
    
    # check if master is commanding
    if event.master != master:
        bot.send_message(master_chat_id, "You are not the master of this event")
        return
    
    username = parts[2]
    try:
        candidate = User.objects.get(username=username)
    except User.DoesNotExist:
        bot.send_message(master_chat_id, f"User {username} not found")
        return
    
    if is_pending(candidate, event):
        result = accept(candidate, event)
        if result:
            bot.send_message(master_chat_id, result)
        else:
            bot.send_message(master_chat_id, f"User {username} is now participating in event {event_id}")
            bot.send_message(candidate.tg_chat_id, f"You were accepted to participate in event {event_id}")
    else:
        bot.send_message(master_chat_id, f"User {username} is not pending for event {event_id}")

@bot.message_handler(commands=['allpending'])
def send_allpending(message):
    master_chat_id, master = check_and_get_User(message)
    if not master:
        return

    text = get_all_pending(master)

    bot.send_message(master_chat_id, text)

@bot.message_handler(commands=['decline'])
def send_decline(message):
    master_chat_id, master = check_and_get_User(message)
    if not master:
        return

    parts = message.text.split()
    # check if user is stupid 
    if len(parts) != 3:
        bot.send_message(master_chat_id, "Usage: /decline <event_id> <username>")
        return
    
    try:
        event_id = int(parts[1])
        event = Event.objects.get(id=event_id)
    except (ValueError, Event.DoesNotExist):
        bot.send_message(master_chat_id, "Event not found")
        return
    
    # check if master is commanding
    if event.master != master:
        bot.send_message(master_chat_id, "You are not the master of this event")
        return
    
    username = parts[2]
    try:
        candidate = User.objects.get(username=username)
    except User.DoesNotExist:
        bot.send_message(master_chat_id, f"User {username} not found")
        return
    
    if is_pending(candidate, event):
        decline(candidate, event)
        bot.send_message(master_chat_id, f"User {username} declined for event {event_id}")
        bot.send_message(candidate.tg_chat_id, f"Your praticipation in event {event_id} was declined")
    else:
        bot.send_message(master_chat_id, f"User {username} is not pending for event {event_id}")
    

@bot.message_handler(commands=['notifications'])
def send_notifications(message):
    logMsg("CALLED")

    chat_id, user = check_and_get_User(message)
    if not user:
        return
    editing_notifications[chat_id] = True
    bot.send_message(chat_id, notif_text(user))

@bot.message_handler(func=lambda m: m.text and not m.text.startswith('/') and m.text.lower() in ['on', 'off', 'end'])
def continue_notifications(message):
    chat_id = message.chat.id
    user = get_user(chat_id)

    if not editing_notifications.get(chat_id):
        logErr(f'USER {chat_id} IS NOT EDITING NOTIFICATIONS, BUT SENT ON/OFF')
        return

    operation = message.text.lower()

    if operation == 'on':
        notif_on(user)
        bot.send_message(chat_id, "Notifications ON")
    elif operation == 'off':
        notif_off(user)
        bot.send_message(chat_id, "Notifications OFF")
    elif operation == 'end':
        editing_notifications[chat_id] = False
        bot.send_message(chat_id, "Notifications editing finished")
        logMsg(f"{user.username} NOTIF EDITING FINISHED")

@bot.message_handler(func=lambda m: m.text and not m.text.startswith('/'))
def continue_link(message):
    chat_id = message.chat.id

    if editing_notifications.get(chat_id):
        return

    if chat_id not in pending:
        logMsg(f'USER SENT - {message.text} - AND GOT INTO link HANDLER')
        bot.send_message(chat_id, "Perhaps you want to log in. Do it with /link")
        return
    
    state = pending[chat_id]['state']

    if state == 'waiting_username':
        username = message.text

        try:
            user = User.objects.get(username=username) 
            pending[chat_id]['state'] = 'waiting_code'
            pending[chat_id]['username'] = username
            logMsg("USER FOUND SUCCESS")
            bot.send_message(chat_id, "Please, send your code from website")
        except User.DoesNotExist:
            logErr(f"USER {username} NOT FOUND")
            bot.send_message(chat_id, "Such user doesn't exist. Try again with /link")
            del pending[chat_id]

    elif state == 'waiting_code':
        username = pending[chat_id]['username']
        code = message.text
        
        try:
            user = User.objects.get(username=username)  
            print(f"WANT CODE = {user.tg_temp_code}")
            if user.tg_temp_code == code:
                now = timezone.now()
                logMsg("CORR CODE SUCCESS")
                if now - user.tg_created_at < timedelta(minutes=DELAY_EXPIRE):
                    link(user, chat_id)
                    linked[chat_id] = True  
                    logMsg("ACC LINK SUCCESS")
                    bot.send_message(chat_id, "✅ Account linked!\nNow you have access to /adv_help",)
                    bot.send_message(chat_id, "ATTENTION! Your notitfications are off! turn 'em on with /notifications")
                else:
                    logErr("code expired")
                    bot.send_message(chat_id, "❌ Code expired. Generate a new one on the website")
            else:
                logMsg(f"\nEXPECTED : {user.tg_temp_code}\nGOT : {code}")
                bot.send_message(chat_id, "❌ Wrong code. Try again with /link")
            
            del pending[chat_id]
            
        except User.DoesNotExist:
            logMsg(f"USER {username} NOT FOUND")
            bot.send_message(chat_id, "❌ User not found. Try again with /link")
            del pending[chat_id]

start_workers(WORKERS)
threading.Thread(target=fetch_and_queue_notifications, daemon=True).start()

send_linked_on()

signal.signal(signal.SIGINT, send_linked_shutdown)
signal.signal(signal.SIGTERM, send_linked_shutdown)

print(f"MSG | BOT | BOT IS RUNNING ... ") # idk, custom log for beauty
bot.infinity_polling()
