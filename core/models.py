from django.db import models


class Course(models.Model):
    LEVELS = [('beginner', 'Başlanğıc'), ('middle', 'Orta'), ('advanced', 'İrəli')]
    title = models.CharField('Ad', max_length=150)
    slug = models.SlugField(unique=True)
    description = models.TextField('Qısa təsvir')
    icon = models.CharField('Emoji', max_length=4, default='💻')
    level = models.CharField(max_length=10, choices=LEVELS, default='beginner')
    is_premium = models.BooleanField('Premium kurs', default=False)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created']

    def __str__(self):
        return self.title


class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField('Dərsin adı', max_length=150)
    order = models.PositiveIntegerField('Sıra', default=1)
    content = models.TextField('Məzmun (HTML)', help_text='Kod üçün: <pre><code>...</code></pre>')
    is_free_preview = models.BooleanField('Premium kursda pulsuz önizləmə', default=False)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f'{self.course.title}: {self.title}'


from django.contrib.auth.models import User


class Progress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='progress')
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='done_by')
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'lesson')


class Challenge(models.Model):
    CATS = [('web', 'Veb'), ('crypto', 'Kriptoqrafiya'), ('linux', 'Linux'),
            ('forensics', 'Forensika'), ('misc', 'Digər')]
    DIFFS = [('easy', 'Asan'), ('medium', 'Orta'), ('hard', 'Çətin')]
    title = models.CharField('Ad', max_length=150)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=10, choices=CATS, default='misc')
    difficulty = models.CharField(max_length=10, choices=DIFFS, default='easy')
    points = models.PositiveIntegerField('Xal', default=10)
    description = models.TextField('Tapşırıq (HTML)')
    hint = models.CharField('İpucu', max_length=300, blank=True)
    flag = models.CharField('Flag (düzgün cavab)', max_length=200)
    is_premium = models.BooleanField('Premium tapşırıq', default=False)
    explanation = models.TextField('Həll izahı (həll olunandan sonra göstərilir)', blank=True)

    class Meta:
        ordering = ['points']

    def __str__(self):
        return self.title


class Solve(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='solves')
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE, related_name='solves')
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'challenge')