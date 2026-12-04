import re
from django.contrib.auth.models import User
from django.db import models


def norm(s):
    return ' '.join(str(s).lower().split())


class Room(models.Model):
    DIFFS = [('easy', 'Asan'), ('medium', 'Orta'), ('hard', 'Çətin')]
    CATS = [('web', 'Veb'), ('linux', 'Linux'), ('network', 'Şəbəkə'), ('crypto', 'Kriptoqrafiya'), ('python', 'Python')]
    title = models.CharField('Ad', max_length=150)
    slug = models.SlugField(unique=True)
    icon = models.CharField('Emoji', max_length=4, default='🏠')
    summary = models.CharField('Qısa təsvir', max_length=240)
    difficulty = models.CharField(max_length=10, choices=DIFFS, default='easy')
    category = models.CharField(max_length=10, choices=CATS, default='web')
    minutes = models.PositiveIntegerField('Müddət (dəq)', default=20)
    is_premium = models.BooleanField('Premium otaq', default=False)
    order = models.PositiveIntegerField('Sıra', default=1)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title

    def qids(self):
        return [q.id for t in self.tasks.all() for q in t.questions.all()]

    @property
    def total_questions(self):
        return len(self.qids())

    @property
    def total_xp(self):
        return sum(q.points for t in self.tasks.all() for q in t.questions.all())


class Task(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='tasks')
    order = models.PositiveIntegerField('Sıra', default=1)
    title = models.CharField('Tapşırığın adı', max_length=150)
    content = models.TextField('Məzmun (HTML)', blank=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f'{self.room.title}: {self.title}'


class Question(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='questions')
    order = models.PositiveIntegerField('Sıra', default=1)
    text = models.CharField('Sual', max_length=300)
    answer = models.CharField('Cavab', max_length=200, help_text='Bir neçə qəbul olunan cavab: a|b|c')
    hint = models.CharField('İpucu', max_length=300, blank=True)
    points = models.PositiveIntegerField('XP', default=5)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.text[:60]

    @property
    def mask(self):
        return re.sub(r'[^\W_]', '*', self.answer.split('|')[0])

    @property
    def shown_answer(self):
        return self.answer.split('|')[0]

    def is_correct(self, given):
        g = norm(given)
        return bool(g) and g in [norm(a) for a in self.answer.split('|')]


class Answered(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='answered')
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answered_by')
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'question')
