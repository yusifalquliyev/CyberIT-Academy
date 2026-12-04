from django.shortcuts import render
from django.contrib.auth.models import User
from courses.models import Course, Lesson
from accounts.models import has_premium
from sections.models import Section


def home(request):
    return render(request, 'index.html', {
        'courses': Course.objects.all()[:6],
        'tops': Section.objects.filter(parent__isnull=True).prefetch_related('children'),
        'n_courses': Course.objects.count(),
        'n_lessons': Lesson.objects.count(),
        'n_users': User.objects.count(),
    })


def premium(request):
    return render(request, 'premium.html', {'is_premium': has_premium(request.user)})
