from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from courses.models import Course
from sections.models import Section


class StaticSitemap(Sitemap):
    priority = 0.8

    def items(self):
        return ['home', 'sections', 'paths', 'rooms', 'courses', 'labs', 'premium', 'playground', 'privacy', 'terms', 'refund', 'contact']

    def location(self, item):
        return reverse(item)


class CourseSitemap(Sitemap):
    priority = 0.7

    def items(self):
        return Course.objects.all()

    def location(self, obj):
        return reverse('course_detail', args=[obj.slug])


class SectionSitemap(Sitemap):
    priority = 0.7

    def items(self):
        return Section.objects.all()

    def location(self, obj):
        return reverse('section', args=[obj.slug])
