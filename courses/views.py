from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from accounts.models import has_premium
from .models import Course, Lesson, Progress


def done_ids(user):
    if not user.is_authenticated:
        return set()
    return set(Progress.objects.filter(user=user).values_list('lesson_id', flat=True))


def course_list(request):
    q = request.GET.get('q', '').strip()
    level = request.GET.get('level', '')
    kind = request.GET.get('kind', '')
    courses = Course.objects.all()
    if q:
        courses = courses.filter(Q(title__icontains=q) | Q(description__icontains=q))
    if level:
        courses = courses.filter(level=level)
    if kind == 'free':
        courses = courses.filter(is_premium=False)
    elif kind == 'premium':
        courses = courses.filter(is_premium=True)
    return render(request, 'courses/list.html', {
        'courses': courses, 'q': q, 'level': level, 'kind': kind, 'levels': Course.LEVELS})


def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug)
    allowed = (not course.is_premium) or has_premium(request.user)
    lessons = list(course.lessons.all())
    done = done_ids(request.user)
    finished = sum(1 for l in lessons if l.pk in done)
    percent = int(finished * 100 / len(lessons)) if lessons else 0
    return render(request, 'courses/detail.html', {
        'course': course, 'lessons': lessons, 'allowed': allowed,
        'done': done, 'finished': finished, 'percent': percent})


def lesson_detail(request, slug, pk):
    course = get_object_or_404(Course, slug=slug)
    lesson = get_object_or_404(Lesson, pk=pk, course=course)
    allowed = (not course.is_premium) or lesson.is_free_preview or has_premium(request.user)
    lessons = list(course.lessons.all())
    idx = lessons.index(lesson)
    nxt = lessons[idx + 1] if idx + 1 < len(lessons) else None
    done = done_ids(request.user)
    return render(request, 'courses/lesson.html', {
        'course': course, 'lesson': lesson, 'lessons': lessons, 'allowed': allowed,
        'next': nxt, 'done': done, 'is_done': lesson.pk in done})


@login_required
def toggle_done(request, slug, pk):
    if request.method == 'POST':
        lesson = get_object_or_404(Lesson, pk=pk, course__slug=slug)
        course = lesson.course
        if (not course.is_premium) or lesson.is_free_preview or has_premium(request.user):
            obj, created = Progress.objects.get_or_create(user=request.user, lesson=lesson)
            if not created:
                obj.delete()
    return redirect('lesson', slug=slug, pk=pk)
