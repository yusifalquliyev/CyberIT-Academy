from django.db import models


class Section(models.Model):
    ACCENTS = [('green', 'Yaşıl'), ('cyan', 'Mavi'), ('gold', 'Qızılı'),
               ('violet', 'Bənövşəyi'), ('red', 'Qırmızı')]
    title = models.CharField('Ad', max_length=100)
    slug = models.SlugField(unique=True)
    icon = models.CharField('Emoji', max_length=4, default='📁')
    tagline = models.CharField('Qısa şüar', max_length=160, blank=True)
    description = models.TextField('Təsvir', blank=True)
    accent = models.CharField('Rəng', max_length=10, choices=ACCENTS, default='green')
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE,
                               related_name='children', verbose_name='Ana bölmə')
    order = models.PositiveIntegerField('Sıra', default=1)
    courses = models.ManyToManyField('courses.Course', blank=True, related_name='sections',
                                     verbose_name='Kurslar')

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return f'{self.parent.title} / {self.title}' if self.parent else self.title

    def all_courses(self):
        from courses.models import Course
        ids = set(self.courses.values_list('pk', flat=True))
        for ch in self.children.all():
            ids |= set(ch.courses.values_list('pk', flat=True))
        return Course.objects.filter(pk__in=ids)
