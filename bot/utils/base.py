from loginapp.models import User
from wishes.models import Wish
from notifapp.models import Notification
from event.models import Event
from bot.utils.logger import *

# Db queries and logs

def get_user(chat_id):
    user = User.objects.get(tg_chat_id=chat_id)
    return user

def get_linked_users():
    linked_users = User.objects.filter(tg_linked=True, tg_chat_id__isnull=False)
    return linked_users

def get_wishes(user):
    logMsg(f'GETTING WISHES FOR {user.username}...')
    return Wish.objects.filter(user = user)

def get_account(user):
    data = [user.username, user.first_name]

    logMsg(f"COLLECTING DATA FOR {user.username} : {data}...")
    return data

def get_followings(user):
    followings = list(user.following.all())

    logMsg(f"GETTING FOLLOWNIGS FOR {user.username}...")
    return followings

def get_followers(user):
    followers = list(user.followers.all())

    logMsg(f"GETTING FOLLOWERS FOR {user.username}...")
    return followers

def get_notif(user):
    return "ON" if user.tg_notifications_on else "OFF"

def notif_on(user):
    logMsg(f"SETTING {user.username} NOTIFICATIONS ON...")
    user.tg_notifications_on = True
    user.save()
    logScs(f"{user.username} NOTIFICATIONS ARE {get_notif(user)}")

def notif_off(user):
    logMsg(f"SETTING {user.username} NOTIFICATIONS OFF...")
    user.tg_notifications_on = False
    user.save()
    logScs(f"{user.username} NOTIFICATIONS ARE {get_notif(user)}")

  
def link(user, chat_id):
    user.tg_chat_id = chat_id
    user.tg_linked = True
    user.tg_temp_code = None
    user.tg_created_at = None
    user.save()
    logScs(f'USER {user.username} LINKED SUCCESS')

def unlink(user):
    from bot.utils.check_get import linked  
    if user.tg_chat_id in linked:
        del linked[user.tg_chat_id]
    
    user.tg_chat_id = None
    user.tg_linked = False
    user.save()
    logMsg(f'USER {user.username} UNLINKED SUCCESS')

def get_events(user):
    master_events = Event.objects.filter(master=user)
    participate_events = user.events_participating.all()

    return master_events, participate_events

def is_pending(user, event):
    return user in event.pending.all()

def accept(user, event):
    if event.cur_people < event.max_people:
        event.pending.remove(user)
        event.participants.add(user)
        event.cur_people += 1

        event.save()
        return None
    else:
        decline_all(event)
        return "Can't add user - event is full\nDeleting all pendings"

def decline(user, event):
    event.pending.remove(user)
    event.save()

def decline_all(event):
    for user in event.pending.all():
        event.pending.remove(user)
    event.save()

def delete_participant(user, event):
    event.participants.remove(user)
    event.cur_people -= 1
    event.save()

def get_notifications():
    notifications = Notification.objects.filter(sent=False)
    logScs(f"GOT {len(list(notifications))} NOTIFICATIONS TO BE SENT") if notifications else logMsg("NO NOTIFICATIONS TO BE SENT")
    return notifications

def get_all_pending(master):
    events = Event.objects.filter(master=master)

    text = ""

    for event in events:
        pending_users = event.pending.all()
        for pending_user in pending_users:
            text += f"{pending_user.username} to event {event.id}"
        text += '\n'

    return text
