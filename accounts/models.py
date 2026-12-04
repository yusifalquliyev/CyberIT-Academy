from datetime import date
from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    is_premium = models.BooleanField('Premium', default=False)
    premium_until = models.DateField('Bitmə tarixi', null=True, blank=True)

    def __str__(self):
        return self.user.username


@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


def has_premium(user):
    if not user.is_authenticated:
        return False
    if user.is_superuser:
        return True
    p, _ = Profile.objects.get_or_create(user=user)
    return p.is_premium and (p.premium_until is None or p.premium_until >= date.today())
