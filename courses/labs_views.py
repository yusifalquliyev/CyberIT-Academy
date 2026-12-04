import hmac
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from django.db.models import Sum, Count
from accounts.models import has_premium
from .models import Challenge, Solve


def lab_list(request):
    cat = request.GET.get('cat', '')
    items = Challenge.objects.all()
    if cat:
        items = items.filter(category=cat)
    solved, my_points = set(), 0
    if request.user.is_authenticated:
        mine = Solve.objects.filter(user=request.user).select_related('challenge')
        solved = {s.challenge_id for s in mine}
        my_points = sum(s.challenge.points for s in mine)
    return render(request, 'labs/list.html', {
        'items': items, 'cat': cat, 'cats': Challenge.CATS,
        'solved': solved, 'my_points': my_points})


def lab_detail(request, slug):
    ch = get_object_or_404(Challenge, slug=slug)
    allowed = (not ch.is_premium) or has_premium(request.user)
    solved = request.user.is_authenticated and Solve.objects.filter(user=request.user, challenge=ch).exists()
    msg = None
    if request.method == 'POST' and allowed:
        if not request.user.is_authenticated:
            return redirect('login')
        sent = request.POST.get('flag', '').strip()
        if hmac.compare_digest(sent.encode(), ch.flag.encode()):
            Solve.objects.get_or_create(user=request.user, challenge=ch)
            solved, msg = True, 'ok'
        else:
            msg = 'bad'
    return render(request, 'labs/detail.html', {'ch': ch, 'allowed': allowed, 'solved': solved, 'msg': msg})


def leaderboard(request):
    rows = (User.objects.annotate(points=Sum('solves__challenge__points'), n=Count('solves'))
            .filter(n__gt=0).order_by('-points', 'username')[:20])
    return render(request, 'labs/leaderboard.html', {'rows': rows})