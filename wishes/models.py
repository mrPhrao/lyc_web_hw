from django.db import models
from django.conf import settings

# Create your models here.

class Wish(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,  
        related_name='wishes',
    )

    title = models.CharField(max_length=100)
    comment = models.CharField(max_length=1000, blank=True)  
    pic = models.ImageField(upload_to='wish_pics/', blank=True, null=True)
    price = models.CharField(max_length=100, blank=True)
    url = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)  
    updated_at = models.DateTimeField(auto_now=True)
          
    is_public = models.BooleanField(default=False) 

    category = models.CharField(
        choices= [('Education', 'Education'),
        ('Clothes', 'Clothes'),
        ('Electronics', 'Electronics'),
        ('Books', 'Books'),
        ('Travel', 'Travel'),
        ('Tickets', 'Tickets'),
        ('Games', 'Games'),
        ('Pets', 'Pets'),
        ('Gift_Cards', 'Gift_Cards'),
        ('Other', 'Other'),
        ],
        default='Other',
        max_length=20
    )       

    def __str__(self):
        return self.title
    