from django.conf import settings
from accounts.models import has_premium


def site(request):
    return {'SITE': getattr(settings, 'SITE', {}), 'IS_PREMIUM': has_premium(request.user)}