from django.contrib import admin
from .models import Room, Task, Question


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1


class TaskInline(admin.TabularInline):
    model = Task
    extra = 0
    show_change_link = True


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'difficulty', 'minutes', 'is_premium', 'order')
    list_editable = ('order',)
    prepopulated_fields = {'slug': ('title',)}
    inlines = [TaskInline]


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'room', 'order')
    inlines = [QuestionInline]
