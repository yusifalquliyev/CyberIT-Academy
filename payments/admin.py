from django.contrib import admin
from .models import Order, mark_paid


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('code', 'user', 'plan', 'amount', 'status', 'provider', 'created', 'paid_at')
    list_filter = ('status', 'plan', 'provider')
    search_fields = ('user__username', 'reference', 'transaction_id')
    readonly_fields = ('reference', 'created', 'paid_at')
    actions = ['approve']

    @admin.display(description='Kod')
    def code(self, obj):
        return obj.reference[:8].upper()

    @admin.action(description='Ödənilib kimi təsdiqlə və premium ver')
    def approve(self, request, queryset):
        n = 0
        for o in queryset.exclude(status='paid'):
            mark_paid(o, 'MANUAL')
            n += 1
        self.message_user(request, f'{n} sifariş təsdiqləndi, premium verildi.')
