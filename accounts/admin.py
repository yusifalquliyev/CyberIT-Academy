from django.contrib import admin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'is_premium', 'premium_until')
    list_editable = ('is_premium', 'premium_until')
    search_fields = ('user__username',)
