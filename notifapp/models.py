from django.db import models
from loginapp.models import User
from wishes.models import Wish
from event.models import Event

# Shutdowns in tg happen quite often so I gotta keep notifications in db to send them even after shutdown

class Notification(models.Model):
    class Type(models.TextChoices):
        NEW_FOLLOW = 'new_follower',
        UNFOLLOW = 'unfollower',
        EDITED_DATA = 'data_edited',

        NEW_WISH = 'new_wish',
        EDT_WISH = 'wish_edited',
        RMV_WISH = 'wish_removed',

        # new types of notifications (upd from 01.04.2026)
        NEW_EVENT = 'new_event'

        ATT_EVENT = 'new_willing_to_attend',
        DCL_EVENT = 'new_willing_to_leave',
        EDT_EVENT = 'event_edited',

        RMV_EVENT = 'event_removed'
        RMV_EVENT_SCS = 'event_removed_bcs_completed',
        RMV_EVENT_CCL = 'event_removed_bsc_cancelled'

    send_to = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notifications'
    )

    notif_type = models.CharField(max_length=50, choices=Type.choices)
    sent = models.BooleanField(default=False)
    text = models.CharField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    about_user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True, blank=True,
        related_name='sent_notifications'
    )

    about_wish = models.ForeignKey(
        Wish,
        on_delete=models.CASCADE,
        blank=True, null=True,
    )

    about_event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        blank=True, null=True
    )

    def __str__(self):
        return f"{self.notif_type} for {self.send_to.username}"
    
    # Function generates text according to type of notification
    def generate_text(self):
        type = self.notif_type

        if type == self.Type.EDITED_DATA:
            text = f"{self.about_user.username} edited his personal data!"
        elif type == self.Type.EDT_WISH:
            text = f"{self.about_user.username} edited his wish {self.about_wish.title}!"
        elif type == self.Type.NEW_FOLLOW:
            text = f"You have a new follower - {self.about_user.username}!"
        elif type == self.Type.NEW_WISH:
            text = f"{self.about_user.username} added a new wish {self.about_wish.title}!"

        elif type == self.Type.RMV_WISH:
            text = f"{self.about_user.username} removed his wish {self.about_wish.title}!"
        elif type == self.Type.UNFOLLOW:
            text = f"{self.about_user.username} just unfollowed you!"
            
        elif type == self.Type.NEW_EVENT:
            text = f"{self.about_user.username} created a new event: {self.about_event.title}!"
        elif type == self.Type.ATT_EVENT:
            text = f"{self.about_user.username} wants to attend your event: {self.about_event.title}!\nSend /accept to accept him and /decline to decline"
        elif type == self.Type.DCL_EVENT:
            text = f"{self.about_user.username} decided not to attend your event: {self.about_event.title}!"
        elif type == self.Type.EDT_EVENT:
            text = f"{self.about_user.username} edited event: {self.about_event.title}!"
        elif type == self.Type.RMV_EVENT:
            text = f"{self.about_user.username} removed event: {self.about_event.title}!"
        elif type == self.Type.RMV_EVENT_SCS:
            text = f"Your event {self.about_event.title} has been removed because it's completed!"
        elif type == self.Type.RMV_EVENT_CCL:
            text = f"Your event {self.about_event.title} has been cancelled!"
            
        
        
        self.text = f"{text}\nCreated at {self.created_at.strftime('%d.%m.%Y %H:%M')}" if self.created_at else text