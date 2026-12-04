from django.db import models


class Path(models.Model):
    ACCENTS = [('green', 'Yaşıl'), ('cyan', 'Mavi'), ('gold', 'Qızılı'), ('violet', 'Bənövşəyi'), ('red', 'Qırmızı')]
    title = models.CharField('Ad', max_length=120)
    slug = models.SlugField(unique=True)
    icon = models.CharField('Emoji', max_length=4, default='🚀')
    tagline = models.CharField('Qısa şüar', max_length=180, blank=True)
    accent = models.CharField('Rəng', max_length=10, choices=ACCENTS, default='green')
    order = models.PositiveIntegerField('Sıra', default=1)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class Step(models.Model):
    STAGES = [(1, 'Başlanğıc'), (2, 'Orta'), (3, 'İrəli')]
    path = models.ForeignKey(Path, on_delete=models.CASCADE, related_name='steps')
    order = models.PositiveIntegerField('Sıra', default=1)
    stage = models.PositiveSmallIntegerField('Mərhələ', choices=STAGES, default=1)
    title = models.CharField('Addım adı', max_length=150)
    text = models.CharField('Qısa izah', max_length=300, blank=True)
    course = models.ForeignKey('courses.Course', null=True, blank=True, on_delete=models.SET_NULL, verbose_name='Kurs')
    link = models.CharField('Keçid (kurs yoxdursa)', max_length=200, blank=True)
    link_label = models.CharField('Düymə mətni', max_length=60, blank=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f'{self.path.title}: {self.title}'
