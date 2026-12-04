from django.contrib import admin
from .models import Path, Step


class StepInline(admin.StackedInline):
    model = Step
    extra = 1


@admin.register(Path)
class PathAdmin(admin.ModelAdmin):
    list_display = ('title', 'accent', 'order')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [StepInline]
