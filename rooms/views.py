from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.cache import cache
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.views.decorators.http import require_POST
from accounts.models import has_premium
from .models import Room, Question, Answered
from .stats import get_stats


def _done(user):
    return set(Answered.objects.filter(user=user).values_list('question_id', flat=True)) if user.is_authenticated else set()


def room_list(request):
    cat, diff = request.GET.get('cat', ''), request.GET.get('diff', '')
    qs = Room.objects.prefetch_related('tasks__questions')
    if cat:
        qs = qs.filter(category=cat)
    if diff:
        qs = qs.filter(difficulty=diff)
    done = _done(request.user)
    items = []
    for r in qs:
        ids = r.qids()
        n = len([i for i in ids if i in done])
        items.append({'r': r, 'n': n, 'total': len(ids), 'pct': int(100 * n / len(ids)) if ids else 0})
    return render(request, 'rooms/list.html', {'items': items, 'cat': cat, 'diff': diff, 'cats': Room.CATS, 'diffs': Room.DIFFS})


def room_detail(request, slug):
    room = get_object_or_404(Room.objects.prefetch_related('tasks__questions'), slug=slug)
    allowed = (not room.is_premium) or has_premium(request.user)
    done = _done(request.user)
    tasks, first = [], True
    for t in room.tasks.all():
        locked = room.is_premium and not allowed and not first
        qs = [{'q': q, 'solved': q.id in done} for q in t.questions.all()]
        tasks.append({'t': t, 'locked': locked, 'qs': qs, 'done': sum(1 for x in qs if x['solved']), 'total': len(qs)})
        first = False
    ids = room.qids()
    n = len([i for i in ids if i in done])
    return render(request, 'rooms/detail.html', {
        'room': room, 'tasks': tasks, 'allowed': allowed, 'n': n, 'total': len(ids),
        'pct': int(100 * n / len(ids)) if ids else 0, 'xp_total': room.total_xp})


@login_required
@require_POST
def answer(request, slug, qid):
    q = get_object_or_404(Question, pk=qid, task__room__slug=slug)
    room = q.task.room
    back = reverse('room', args=[slug]) + f'#q{q.id}'
    first = room.tasks.first()
    if room.is_premium and not has_premium(request.user) and q.task_id != first.id:
        messages.error(request, 'Bu tapşırıq premium üzvlər üçündür.')
        return redirect(back)
    key = f'ans:{request.user.id}'
    cache.add(key, 0, 60)
    if cache.incr(key) > 25:
        messages.error(request, 'Çox tez cəhd edirsən. Bir dəqiqə gözlə.')
        return redirect(back)
    if Answered.objects.filter(user=request.user, question=q).exists():
        messages.info(request, 'Bu sualı artıq həll etmisən.')
    elif q.is_correct(request.POST.get('answer', '')):
        Answered.objects.get_or_create(user=request.user, question=q)
        messages.success(request, f'Düzgün cavab! +{q.points} XP')
    else:
        messages.error(request, 'Yanlış cavab. Yenidən cəhd et.')
    return redirect(back)


def profile(request, username):
    u = get_object_or_404(User, username=username)
    return render(request, 'rooms/profile.html', {'u': u, 'st': get_stats(u)})
