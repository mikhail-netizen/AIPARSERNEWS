from django.contrib import admin
from apps.models import Event, Mention


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'real_outcome')
    list_editable = ('real_outcome',)
    list_filter = ('title', 'created_at', 'real_outcome')
    search_fields = ('title', 'real_outcome')
    ordering = ('-created_at',)

@admin.register(Mention)
class MentionAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'real_outcome', 'source')
    list_editable = ('real_outcome',)
    list_filter = ('title', 'created_at', 'real_outcome', 'source', 'url')
    search_fields = ('title', 'real_outcome',)
    ordering = ('-created_at',)

