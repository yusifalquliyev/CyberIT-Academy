from django.shortcuts import render, get_object_or_404
from .models import Section


def overview(request):
    tops = Section.objects.filter(parent__isnull=True).prefetch_related('children')
    return render(request, 'sections/overview.html', {'tops': tops})


def detail(request, slug):
    s = get_object_or_404(Section, slug=slug)
    return render(request, 'sections/detail.html', {
        's': s, 'children': s.children.all(), 'courses': s.all_courses()})
