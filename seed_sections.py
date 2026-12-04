import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from sections.models import Section
from courses.models import Course

TREE = [
    ('Kibertəhlükəsizlik', 'kiber', '🛡️', 'Müdafiədən hücuma: real təhdidləri anla və qoru.', 'green', [
        ('Veb təhlükəsizlik', 'veb-tehlukesizlik', '🕸️'), ('Kriptoqrafiya', 'kriptoqrafiya', '🔐'),
        ('Şəbəkə təhlükəsizliyi', 'sebeke-tehlukesizliyi', '📡'), ('Forensika', 'forensika', '🔎'),
        ('Etik hakerlik', 'etik-hakerlik-bolmesi', '🎯')]),
    ('İT', 'it', '💻', 'Texnologiyanın əsasları: Linux, şəbəkələr, verilənlər bazası.', 'cyan', [
        ('Linux', 'linux', '🐧'), ('Şəbəkələr', 'sebekeler', '🌐'),
        ('Verilənlər bazası', 'sql', '🗄️'), ('Veb inkişaf', 'veb-inkisaf', '🧩')]),
    ('Python', 'python', '🐍', 'Sıfırdan avtomatlaşdırmaya və təhlükəsizlik skriptlərinə.', 'gold', [
        ('Python əsasları', 'python-esaslari', '📘'), ('Avtomatlaşdırma', 'avtomatlasdirma', '⚙️'),
        ('Python ilə kiber', 'python-kiber', '🕵️')]),
]
LINKS = {'kiber-esaslar': 'kiber', 'etik-hakerlik': 'etik-hakerlik-bolmesi'}

for i, (title, slug, icon, tag, accent, subs) in enumerate(TREE, 1):
    top, _ = Section.objects.update_or_create(slug=slug, defaults=dict(
        title=title, icon=icon, tagline=tag, accent=accent, order=i, parent=None))
    for j, (st, ss, si) in enumerate(subs, 1):
        Section.objects.update_or_create(slug=ss, defaults=dict(
            title=st, icon=si, accent=accent, order=j, parent=top))
    print('OK', slug)

for course_slug, sec_slug in LINKS.items():
    c = Course.objects.filter(slug=course_slug).first()
    if c:
        Section.objects.get(slug=sec_slug).courses.add(c)
        print('Linked', course_slug, '->', sec_slug)
