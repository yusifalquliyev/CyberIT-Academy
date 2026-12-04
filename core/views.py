from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.conf import settings
from django.http import HttpResponse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from courses.models import Course, Lesson
from accounts.models import has_premium
from sections.models import Section
from paths.models import Path
from rooms.models import Room
from .models import Subscriber

EXAMPLES = [
    {'title': 'Salam dünya', 'code': 'ad = "Dünya"\nprint(f"Salam, {ad}!")'},
    {'title': 'Dövrlər', 'code': 'for i in range(1, 6):\n    print(i, "x 3 =", i * 3)'},
    {'title': 'Funksiya: faktorial', 'code': 'def faktorial(n):\n    return 1 if n <= 1 else n * faktorial(n - 1)\n\nprint(faktorial(6))'},
    {'title': 'Fibonacci', 'code': 'a, b = 0, 1\nfor _ in range(10):\n    print(a, end=" ")\n    a, b = b, a + b'},
    {'title': 'Parol gücü (kiber)', 'code': 'import string\n\ndef bal(p):\n    b = 0\n    b += len(p) >= 12\n    b += any(c.islower() for c in p)\n    b += any(c.isupper() for c in p)\n    b += any(c.isdigit() for c in p)\n    b += any(c in string.punctuation for c in p)\n    return b\n\nfor p in ["123456", "Salam123", "Salam123!Uzun_Parol"]:\n    print(p, "->", bal(p), "/ 5")'},
    {'title': 'Sezar şifri (kiber)', 'code': 'def sezar(metn, k):\n    out = ""\n    for c in metn:\n        if c.isalpha():\n            baza = ord("A") if c.isupper() else ord("a")\n            out += chr((ord(c) - baza + k) % 26 + baza)\n        else:\n            out += c\n    return out\n\nsifreli = sezar("Hello CyberIT", 3)\nprint(sifreli)\nprint(sezar(sifreli, -3))'},
]


def home(request):
    return render(request, 'index.html', {
        'courses': Course.objects.all()[:6],
        'tops': Section.objects.filter(parent__isnull=True).prefetch_related('children'),
        'paths': Path.objects.all()[:4],
        'top_rooms': Room.objects.prefetch_related('tasks__questions')[:3],
        'n_rooms': Room.objects.count(),
        'n_courses': Course.objects.count(),
        'n_lessons': Lesson.objects.count(),
        'n_users': User.objects.count(),
    })


def premium(request):
    m, y = settings.SITE['price_month'], settings.SITE['price_year']
    return render(request, 'premium.html', {
        'is_premium': has_premium(request.user), 'save': m * 12 - y})


def playground(request):
    return render(request, 'playground.html', {'examples': EXAMPLES})


@require_POST
def subscribe(request):
    email = request.POST.get('email', '').strip().lower()
    try:
        validate_email(email)
        Subscriber.objects.get_or_create(email=email)
        messages.success(request, 'Təşəkkürlər! Yeniliklər emailinə gələcək.')
    except ValidationError:
        messages.error(request, 'Email ünvanı düzgün deyil.')
    ref = request.META.get('HTTP_REFERER', '')
    if ref and url_has_allowed_host_and_scheme(ref, allowed_hosts={request.get_host()}):
        return redirect(ref)
    return redirect('home')


def robots(request):
    txt = ('User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /accounts/\n'
           f"Sitemap: {request.build_absolute_uri('/sitemap.xml')}\n")
    return HttpResponse(txt, content_type='text/plain')
