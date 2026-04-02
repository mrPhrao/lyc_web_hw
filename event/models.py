from django.db import models
from loginapp.models import User

# Create your models here.

class Event(models.Model):
    master = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='master_events'  
    )

    participants = models.ManyToManyField(
        User,
        related_name='events_participating',
        blank=True
    )

    pending = models.ManyToManyField(
        User,
        related_name='events_pending',
        blank=True
    )

    title = models.CharField(max_length=100)
    comment = models.CharField(max_length=500, null=True)
    
    pic = models.ImageField(upload_to='event_pics', null=True, blank=True)

    max_people = models.IntegerField()
    cur_people = models.IntegerField(default=0)

    def __str__(self):
        return self.title
    
class EventDate(models.Model):
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name='dates'
    )

    date = models.DateTimeField()

    class Meta:
        ordering= ['date']
        unique_together= ['event', 'date']

    def __str__(self):
        return f"{self.event.title} - {self.date}"