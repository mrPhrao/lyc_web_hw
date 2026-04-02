from .models import Notification
from loginapp.models import User
from wishes.models import Wish

# Random db queries constructing notifications

def data_edited_notification(user : User):
    receivers = user.followers.all()
    for reciever in receivers:
        if reciever.tg_chat_id:
            notification = Notification(
                send_to= reciever,
                notif_type= Notification.Type.EDITED_DATA,
                about_user= user,
            )
            notification.generate_text()
            notification.save()

def wish_edited_notification(user : User, wish : Wish):
    receivers = user.followers.all()
    for receiver in receivers:
        if receiver.tg_chat_id:
            notification = Notification(
                send_to= receiver,
                notif_type= Notification.Type.EDT_WISH,
                about_user= user,
                about_wish= wish,
            )
            notification.generate_text()
            notification.save()

def new_follower_notification(user_who_followed : User, user_na_kogo_podpisalis : User): # fuck endlish languge
    if user_na_kogo_podpisalis.tg_chat_id:
        notification = Notification(
            send_to= user_na_kogo_podpisalis,
            notif_type= Notification.Type.NEW_FOLLOW,
            about_user= user_who_followed,
        )
        notification.generate_text()
        notification.save()

def wish_created_notification(user : User, wish : Wish):
    receivers = user.followers.all()
    for receiver in receivers:
        if receiver.tg_chat_id:
            notification = Notification(
                send_to=receiver,
                notif_type= Notification.Type.NEW_WISH,
                about_user= user,
                about_wish= wish
            )
            notification.generate_text()
            notification.save()

def wish_ispublic_notification(user : User, wish : Wish):
    receivers = user.followers.all()
    for receiver in receivers:
        if receiver.tg_chat_id:
            notification = Notification(
                send_to=receiver,
                notif_type= Notification.Type.PBLC_WISH,
                about_user= user,
                about_wish= wish
            )
            notification.generate_text()
            notification.save()

def wish_removed_notification(user : User, wish : Wish):
    receivers = user.followers.all()
    for receiver in receivers:
        if receiver.tg_chat_id:
            notification = Notification(
                send_to=receiver,
                notif_type= Notification.Type.RMV_WISH,
                about_user= user,
                about_wish= wish
            )
            notification.generate_text()
            notification.save()

def unfollow_notification(user_who_unfollowed : User, user_ot_kogo_otpisalis : User): # line 32 referense
    if user_ot_kogo_otpisalis.tg_chat_id:
        notification = Notification(
            send_to= user_ot_kogo_otpisalis,
            notif_type= Notification.Type.UNFOLLOW,
            about_user = user_who_unfollowed,
        )
        notification.generate_text()
        notification.save()

def attend_notification(user, master, event):
    notification = Notification(
        send_to=master,
        notif_type=Notification.Type.ATT_EVENT,
        about_user=user,
        about_event=event,  
    )
    notification.generate_text()
    notification.save()

def event_edited_notification(event, master):
    receivers = event.participants.all()
    for receiver in receivers:
        notification = Notification(
            send_to=receiver,
            notif_type= Notification.Type.EDT_EVENT,
            about_user=master,
            about_event=event
        )
        notification.generate_text()
        notification.save()

def event_deleted_notification(event, flag):
    receivers = event.participants.all()
    for receiver in receivers:
        notification = Notification(
            send_to=receiver,
            notif_type= flag,
            about_event = event,
        )
        notification.generate_text()
        notification.save()