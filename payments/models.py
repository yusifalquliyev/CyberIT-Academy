import uuid
from datetime import date, timedelta
from django.contrib.auth.models import User
from django.db import models, transaction
from django.utils import timezone

PLAN_DAYS = {'month': 30, 'year': 365}
PLAN_NAMES = {'month': 'Premium aylıq', 'year': 'Premium illik'}


def new_reference():
    return uuid.uuid4().hex


class Order(models.Model):
    STATUSES = [('pending', 'Gözləyir'), ('paid', 'Ödənilib'), ('failed', 'Uğursuz')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    plan = models.CharField(max_length=10)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUSES, default='pending')
    provider = models.CharField(max_length=20)
    reference = models.CharField(max_length=40, unique=True, default=new_reference)
    transaction_id = models.CharField(max_length=80, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    paid_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created']

    def __str__(self):
        return f'{self.user.username} / {self.plan} / {self.status}'


def grant_premium(order):
    from accounts.models import Profile
    prof, _ = Profile.objects.get_or_create(user=order.user)
    if prof.is_premium and prof.premium_until is None:
        return  # artıq müddətsiz premium
    start = prof.premium_until if (prof.is_premium and prof.premium_until and prof.premium_until > date.today()) else date.today()
    prof.is_premium = True
    prof.premium_until = start + timedelta(days=PLAN_DAYS.get(order.plan, 30))
    prof.save()


@transaction.atomic
def mark_paid(order, tx=''):
    o = Order.objects.select_for_update().get(pk=order.pk)
    if o.status == 'paid':
        return o  # təkrar bildiriş: ikinci dəfə premium verilmir
    o.status, o.paid_at, o.transaction_id = 'paid', timezone.now(), tx
    o.save()
    grant_premium(o)
    return o
