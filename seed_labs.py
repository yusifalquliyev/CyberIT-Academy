import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from courses.models import Challenge

items = [
    dict(slug='gizli-mesaj', title='Gizli mesaj', category='crypto', difficulty='easy', points=10,
         description='<p>Bir agent bu mesajı sənə göndərdi. Bu, <b>Base64</b> ilə kodlanıb. Onu aç və flag-i tap:</p><pre><code>Q1lCRVJJVHt3ZWxjb21lX2hhY2tlcn0=</code></pre>',
         hint='Base64 dekoder axtar.', flag='CYBERIT{welcome_hacker}', is_premium=False),
    dict(slug='sezar-cevirmesi', title='Sezar çevirməsi', category='crypto', difficulty='medium', points=25,
         description='<p>Bu mətn <b>ROT13</b> ilə şifrələnib. Aç və flag-i tap:</p><pre><code>PLOREVG{ebg13_vf_abg_rapelcgvba}</code></pre>',
         hint='ROT13: hər hərf əlifbada 13 yer irəli sürüşür.', flag='CYBERIT{rot13_is_not_encryption}', is_premium=False),
    dict(slug='vip-tapsiriq', title='VIP tapşırıq', category='misc', difficulty='hard', points=50,
         description='<p>Premium üzvlər üçün tapşırıq.</p>',
         hint='', flag='CYBERIT{premium_only}', is_premium=True),
]

for data in items:
    slug = data.pop('slug')
    obj, created = Challenge.objects.update_or_create(slug=slug, defaults=data)
    print('Created' if created else 'Updated', slug)
