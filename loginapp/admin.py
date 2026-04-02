from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'tg_linked', 'tg_notifications_on', 'tg_chat_id')
    list_filter = ('tg_linked', 'tg_notifications_on')
    search_fields = ('username', 'tg_chat_id')
    
    fieldsets = UserAdmin.fieldsets + (
        ('Telegram', {'fields': ('tg_chat_id', 'tg_linked', 'tg_notifications_on', 'tg_temp_code', 'tg_created_at')}),
    )

admin.site.register(User, CustomUserAdmin)