import math
from collections import defaultdict
from datetime import timedelta
from django.contrib.auth.models import User
from django.db.models import Sum, Count
from django.utils import timezone
from accounts.models import has_premium
from courses.models import Solve, Progress, Course
from .models import Answered, Room

LESSON_XP = 2


def level_info(xp):
    lvl = 1 + int(math.sqrt(xp / 25))
    lo, hi = 25 * (lvl - 1) ** 2, 25 * lvl ** 2
    return {'level': lvl, 'floor': lo, 'next': hi, 'pct': int(100 * (xp - lo) / (hi - lo))}


def xp_map():
    m = defaultdict(int)
    for uid, s in Solve.objects.values('user').annotate(s=Sum('challenge__points')).values_list('user', 's'):
        m[uid] += s or 0
    for uid, s in Answered.objects.values('user').annotate(s=Sum('question__points')).values_list('user', 's'):
        m[uid] += s or 0
    for uid, n in Progress.objects.values('user').annotate(n=Count('id')).values_list('user', 'n'):
        m[uid] += n * LESSON_XP
    return m


def streak(user):
    days = set()
    for qs in (Solve.objects.filter(user=user), Answered.objects.filter(user=user), Progress.objects.filter(user=user)):
        days.update(qs.values_list('created__date', flat=True))
    today = timezone.localdate()
    d = today if today in days else today - timedelta(days=1)
    n = 0
    while d in days:
        n += 1
        d -= timedelta(days=1)
    return n


def get_stats(user):
    m = xp_map()
    xp = m.get(user.id, 0)
    info = level_info(xp)
    done_q = set(Answered.objects.filter(user=user).values_list('question_id', flat=True))
    rooms_done = [r for r in Room.objects.prefetch_related('tasks__questions') if r.qids() and set(r.qids()) <= done_q]
    lessons_done = set(Progress.objects.filter(user=user).values_list('lesson_id', flat=True))
    courses_done = sum(1 for c in Course.objects.prefetch_related('lessons')
                       if c.lessons.all() and all(l.id in lessons_done for l in c.lessons.all()))
    solved = Solve.objects.filter(user=user).count() + len(done_q)
    st = streak(user)
    prem = has_premium(user)
    ranked = sorted((u for u, x in m.items() if x > 0), key=lambda u: -m[u])
    rank = ranked.index(user.id) + 1 if user.id in ranked else None
    badges = [
        ('🩸', 'İlk addım', 'İlk sualı və ya flag-i həll et', solved >= 1),
        ('🔟', '10 həll', '10 sual və ya flag həll et', solved >= 10),
        ('🏠', 'Otaq tamamlayıcı', 'Bir otağı tam bitir', len(rooms_done) >= 1),
        ('🎓', 'Kurs bitirən', 'Bir kursun bütün dərslərini bitir', courses_done >= 1),
        ('🔥', '3 günlük seriya', '3 gün ardıcıl öyrən', st >= 3),
        ('⚡', 'Səviyyə 5', '5-ci səviyyəyə çat', info['level'] >= 5),
        ('💎', 'Premium üzv', 'Premium hesab', prem),
    ]
    return {**info, 'xp': xp, 'streak': st, 'solved': solved, 'rooms_done': rooms_done, 'courses_done': courses_done,
            'rank': rank, 'premium': prem, 'badges': [dict(icon=i, name=n, desc=d, got=g) for i, n, d, g in badges],
            'badges_got': sum(1 for b in badges if b[3])}


def leaderboard(limit=20):
    m = xp_map()
    top = sorted((u for u, x in m.items() if x > 0), key=lambda u: -m[u])[:limit]
    users = {u.id: u for u in User.objects.filter(id__in=top)}
    return [{'user': users[i], 'xp': m[i], 'level': level_info(m[i])['level']} for i in top if i in users]
