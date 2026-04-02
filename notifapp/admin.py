from django.contrib import admin
from .models import Notification

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'send_to', 'notif_type', 'sent', 'created_at')
    list_filter = ('notif_type', 'sent', 'created_at')
    search_fields = ('send_to__username', 'about_user__username', 'text')
    readonly_fields = ('created_at',)
    fields = ('send_to', 'notif_type', 'text', 'sent', 'about_user', 'about_wish', 'created_at')