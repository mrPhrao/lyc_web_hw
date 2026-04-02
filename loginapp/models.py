from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

# Create your models here.

class User(AbstractUser):
    age = models.IntegerField(null=True, blank=True)

    following = models.ManyToManyField(
        'self',
        symmetrical=False,
        related_name='followers',
        blank=True
    )

    gender = models.CharField(
        max_length=2,
        choices=[('M', 'Male'), ('F', 'Female'), ('BH', 'Battle helicopter'), ('I', 'Icecream'), ('O', 'Other')],
        null=True,
        blank=True
    )

    phone = models.CharField(max_length=12, blank=True)
    profilePic = models.ImageField(upload_to='media/profile_pics/', blank=True, null=True)

    tg_chat_id = models.BigIntegerField(null=True, blank=True)
    tg_linked = models.BooleanField(default=False)
    tg_notifications_on = models.BooleanField(default=False)
    tg_temp_code = models.CharField(max_length=10, null=True, blank=True)
    tg_created_at = models.DateTimeField(null=True, blank=True)           

    def __str__(self):
        return self.username