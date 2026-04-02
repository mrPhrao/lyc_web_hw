from django.contrib import admin
from .models import Event, EventDate

class EventDateInline(admin.TabularInline):
    model = EventDate
    extra = 1

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'master', 'cur_people', 'max_people')
    list_filter = ('master', 'max_people')
    search_fields = ('title', 'master__username')
    readonly_fields = ['cur_people']
    
    fieldsets = (
        ('Main info', {
            'fields': ('master', 'title', 'comment', 'pic')
        }),
        ('Participants', {
            'fields': ('participants', 'pending', 'cur_people', 'max_people')
        }),
    )
    
    inlines = [EventDateInline]
    
@admin.register(EventDate)
class EventDateAdmin(admin.ModelAdmin):
    list_display = ('id', 'event', 'date')
    list_filter = ('event',)
    search_fields = ('event__title',)