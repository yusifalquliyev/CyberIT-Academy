from django.conf import settings
from accounts.models import has_premium


def site(request):
    tg = settings.SITE.get('telegram', '')
    return {
        'SITE': settings.SITE,
        'IS_PREMIUM': has_premium(request.user),
        'PAY_MODE': settings.PAYMENT['provider'],
        'TG': bool(tg) and tg != 'SENIN_ISTIFADECI_ADIN',
    }
