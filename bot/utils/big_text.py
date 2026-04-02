from bot.utils.logger import *
from bot.utils.base import *

# Just file for keeping big text blocks
# and coding text messages 

def start_text(message):
    text = f"""Hello {message.from_user.first_name}!
I can send you notifications about what is going on on the website.
To get notifications you must do this:
1. Register on the website
2. Send /link command and enter your username
3. Then send your temporar code from website
4. Your account will be linked"""
        
    return text

def help_text():
    text = """Available commands:
/help - Show this message
/link - Link your website account to this bot
/adv_help - More funcs availible as soon as you login"""

    return text

def adv_help_text():
    text = """More commands:
/notifications - Command your notifications
/followers - See all your followers
/following - See all users you are following
/account - See info about linked account
/wishes - See info about your wishes
/link - Link your account from website
/unlink - Unlink your account (after you call this, there is no way back)"""

    return text

def event_help_text():
    text = """How to use events
When somebody wants to attend your event you get notification about it.
It will look like this : 
username wants to attend your event event.title, event.id
to accept him call /accept like this
/accept event.id username
to decline do the same, but use command decline """

    return text

def wishes_text(wishes):
    if wishes:
        logMsg('GOT MANY WISHES')
        text = "Here are all your wishes:\n"
        for i, wish in enumerate(wishes, 1):
            text += f"{i}. Title {wish.title}\n"
            text += f"   Price {wish.price}\n"
            text += "   Public\n" if wish.is_public else "   Private\n"
        text += "See more on your private page!"
    else:
        text = "You have no wishes yet"
        logMsg('GOT NO WISHES')
        
    return text

def account_text(data):
    text = f"Your account info:\nusername:{data[0]}\nfirst name:{data[1]}\n"

    return text

def followings_text(followings):
    text = "Here are all users you are following:\n" if followings else "You aren't following anybody!"

    for i, follower in enumerate(followings):
        text += f"{i + 1}. {follower}\n"

    return text

def followers_text(followers):
    text = "Here are all users that are following you:\n" if followers else "Nobody is folllowing you!"

    for i, follower in enumerate(followers):
        text += f"{i + 1}. {follower}\n"

    return text

def notif_text(user):
    return f"Notifications: {get_notif(user)}\nIf you want to turn them on, send me 'on'\nIf you want to turn them off, send me 'off'\nIf you want to finish process, send me 'end'"

def events_text(master_events, part_events):
    text = "Here are all your master events:\n"
    for i, event in enumerate(master_events):
        text += f"{i + 1}. Title : {event.title} ID : {event.id}\n"
    text += "And here are all events you participate in:\n"
    for i, event in enumerate(part_events):
        text == f"{i+1}. {event.title}"
    
    return text