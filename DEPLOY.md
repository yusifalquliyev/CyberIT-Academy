# Saytı internetə çıxarmaq (PythonAnywhere, addım-addım)

Bu, texniki bilik tələb etməyən ən sadə yoldur. Hostinq qiymətləri və şərtləri dəyişə bilər, ona görə
https://www.pythonanywhere.com/pricing/ səhifəsində yoxla. Öz domenini (məs. cyberit.az) bağlamaq üçün ödənişli plan lazım ola bilər.
Pulsuz planda sayt `istifadəçiadın.pythonanywhere.com` ünvanında işləyir (sınaq üçün kifayətdir).

## 1. Hesab aç
pythonanywhere.com → Pricing → hesab yarat. İstifadəçi adını yadda saxla (aşağıda `USER` kimi yazılıb).

## 2. Faylları yüklə
- **Files** bölməsi → "Upload a file" ilə `CyberIT-Academy-Sonuncu-Yungul.zip` faylını yüklə.
- **Consoles → Bash** aç və yaz:
```
unzip CyberIT-Academy-Sonuncu-Yungul.zip
cd CyberIT-Academy-Sonuncu
```

## 3. Virtual mühit və quraşdırma
Ən yeni mövcud Python (3.12 və ya yuxarı) seç:
```
mkvirtualenv --python=python3.12 cyberit
pip install -r requirements.txt
```
Gizli açar yarat və kopyala (bir yerdə saxla, heç kimə göstərmə):
```
python -c "import secrets; print(secrets.token_urlsafe(60))"
```

## 4. Mühit dəyişənləri ilə baza və məzmun
Bu əmrlər üçün də eyni dəyişənlər lazımdır. Bash-da bir dəfə yaz (SECRET_KEY yerinə kopyaladığın açarı yaz, USER yerinə istifadəçi adını):
```
export DEBUG=0 SECRET_KEY='BURAYA_ACAR' ALLOWED_HOSTS='USER.pythonanywhere.com'
python manage.py migrate
python manage.py seed_all
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

## 5. Web tətbiqi yarat
**Web** bölməsi → **Add a new web app** → **Manual configuration** → Python versiyası (virtual mühitdəki ilə eyni).
- **Source code:** `/home/USER/CyberIT-Academy-Sonuncu`
- **Virtualenv:** `/home/USER/.virtualenvs/cyberit`
- **Static files:** URL `/static/` → Directory `/home/USER/CyberIT-Academy-Sonuncu/staticfiles`
- **Force HTTPS:** aç.

**WSGI configuration file**-ı aç, içindəkilərin hamısını sil və bunu yapışdır:
```python
import os, sys
path = '/home/USER/CyberIT-Academy-Sonuncu'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DEBUG'] = '0'
os.environ['SECRET_KEY'] = 'BURAYA_ACAR'
os.environ['ALLOWED_HOSTS'] = 'USER.pythonanywhere.com'
os.environ['CSRF_TRUSTED_ORIGINS'] = 'https://USER.pythonanywhere.com'
os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```
Yaşıl **Reload** düyməsinə bas. Sayt `https://USER.pythonanywhere.com` ünvanında açılmalıdır.

## 6. Öz domenin (istəyə bağlı)
1. Domen al (registrator saytında). `.com` asandır, `.az` üçün yerli registratorla yoxla.
2. Web bölməsində domeni əlavə et, PythonAnywhere-in göstərdiyi **CNAME** qeydini registratorun DNS bölməsinə yaz.
3. HTTPS sertifikatını Web bölməsində qur.
4. WSGI faylında `ALLOWED_HOSTS` və `CSRF_TRUSTED_ORIGINS` sətirlərinə domeni əlavə et:
   `'USER.pythonanywhere.com,cyberit.az,www.cyberit.az'` və `'https://cyberit.az,https://www.cyberit.az,...'`. Reload et.

## 7. Parol bərpası üçün e-poçt (Gmail)
Gmail hesabında iki mərhələli doğrulamanı aç, sonra "App password" (tətbiq parolu) yarat. WSGI faylına əlavə et:
```python
os.environ['EMAIL_HOST_USER'] = 'sənin@gmail.com'
os.environ['EMAIL_HOST_PASSWORD'] = 'APP_PAROLU'
os.environ['DEFAULT_FROM_EMAIL'] = 'CyberIT Academy <sənin@gmail.com>'
```
Reload et və "Parolu unutdum" ilə sına. (Pulsuz planda xarici SMTP məhdud ola bilər, bunu yoxla.)

## 8. Buraxılışdan sonra
- HTTPS işlədiyini yoxlayandan sonra WSGI-yə `os.environ['HSTS_SECONDS'] = '31536000'` və `FORCE_HTTPS` əlavə etmək olar.
- **Ehtiyat nüsxə:** Tasks bölməsində hər gün bu əmri qur: `/home/USER/.virtualenvs/cyberit/bin/python /home/USER/CyberIT-Academy-Sonuncu/manage.py backup_db`
- Yenilik yükləyəndə: faylları dəyiş, Bash-da `python manage.py migrate` və `collectstatic --noinput` işlət, sonra Reload.
- `/admin/` ünvanına yalnız sən daxil ol, güclü parol seç.
