from django.contrib import admin
from .models import Course, Lesson


class LessonInline(admin.StackedInline):
    model = Lesson
    extra = 1


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'level', 'is_premium')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [LessonInline]
    

from .models import Challenge


@admin.register(Challenge)
class ChallengeAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'difficulty', 'points', 'is_premium')
    prepopulated_fields = {'slug': ('title',)}