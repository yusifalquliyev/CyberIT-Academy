from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.core.cache import cache
from django.contrib.auth.decorators import login_required
from courses.models import Course, Progress
from .forms import RegisterForm
from rooms.stats import get_stats
from .models import has_premium


def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('home')
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def dashboard(request):
    done = set(Progress.objects.filter(user=request.user).values_list('lesson_id', flat=True))
    rows = []
    for c in Course.objects.all():
        ids = [l.pk for l in c.lessons.all()]
        n = len([i for i in ids if i in done])
        if n:
            rows.append({'course': c, 'done': n, 'total': len(ids), 'percent': int(n * 100 / len(ids))})
    return render(request, 'accounts/dashboard.html', {
        'rows': rows, 'is_premium': has_premium(request.user), 'total_done': len(done), 'st': get_stats(request.user)})


class SafeLoginView(LoginView):
    """Brute-force qorunması: eyni istifadəçi adı üçün 15 dəqiqədə 8 uğursuz cəhddən sonra bloklayır."""
    template_name = 'accounts/login.html'
    LIMIT, WINDOW = 8, 900

    def _key(self, form=None):
        data = form.data if form is not None else self.request.POST
        return 'loginfail:' + (data.get('username') or '').strip().lower()[:150]

    def post(self, request, *args, **kwargs):
        if cache.get(self._key(), 0) >= self.LIMIT:
            form = self.get_form()
            form.add_error(None, 'Çox sayda uğursuz cəhd. 15 dəqiqə sonra yenidən cəhd et.')
            return self.render_to_response(self.get_context_data(form=form))
        return super().post(request, *args, **kwargs)

    def form_invalid(self, form):
        key = self._key(form)
        cache.set(key, cache.get(key, 0) + 1, self.WINDOW)
        return super().form_invalid(form)

    def form_valid(self, form):
        cache.delete(self._key(form))
        return super().form_valid(form)
