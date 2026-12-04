from django.contrib import admin
from .models import Section


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'parent', 'accent', 'order')
    list_editable = ('order',)
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ('courses',)
