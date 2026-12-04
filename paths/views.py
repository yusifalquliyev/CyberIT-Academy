from django.shortcuts import render, get_object_or_404
from accounts.models import has_premium
from courses.models import Progress
from .models import Path


def _rows(path, user):
    done = set(Progress.objects.filter(user=user).values_list('lesson_id', flat=True)) if user.is_authenticated else set()
    prem = has_premium(user)
    rows, pcts, last = [], [], None
    for s in path.steps.select_related('course').all():
        pct, status, locked = 0, 'todo', False
        if s.course:
            ids = [l.pk for l in s.course.lessons.all()]
            pct = int(100 * len([i for i in ids if i in done]) / len(ids)) if ids else 0
            status = 'done' if pct == 100 else ('doing' if pct > 0 else 'todo')
            locked = s.course.is_premium and not prem
            pcts.append(pct)
        rows.append({'step': s, 'pct': pct, 'status': status, 'locked': locked, 'new_stage': s.stage != last})
        last = s.stage
    total = int(sum(pcts) / len(pcts)) if pcts else 0
    return rows, total


def path_list(request):
    items = []
    for p in Path.objects.prefetch_related('steps'):
        rows, total = _rows(p, request.user)
        items.append({'p': p, 'n': len(rows), 'courses': sum(1 for r in rows if r['step'].course_id), 'pct': total})
    return render(request, 'paths/list.html', {'items': items})


def path_detail(request, slug):
    p = get_object_or_404(Path, slug=slug)
    rows, total = _rows(p, request.user)
    return render(request, 'paths/detail.html', {'p': p, 'rows': rows, 'pct': total})
