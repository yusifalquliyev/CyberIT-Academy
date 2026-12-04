import base64
import json
from django.core.management.base import BaseCommand
from courses.models import Course, Lesson, Challenge
from sections.models import Section
from paths.models import Path, Step
from courses.management.commands.seed_all import p, ul, code


def b64u(s):
    return base64.urlsafe_b64encode(s.encode()).decode().rstrip('=')


COURSES = [
 dict(slug='web-xss', title='XSS: Cross-Site Scripting', icon='💉', level='middle', premium=False,
  desc='Reflected, Stored və DOM-based XSS: necə işləyir, necə tanınır və necə qorunulur.', lessons=[
  ('XSS nədir?', True, p('XSS (Cross-Site Scripting) zəifliyində hücumçu saytın səhifəsinə öz JavaScript kodunu yeridir və kod digər istifadəçilərin brauzerində <b>saytın etibarlı səlahiyyəti ilə</b> işləyir.') +
   ul('Sessiya cookie-lərini oğurlaya bilər (HttpOnly yoxdursa)', 'İstifadəçi adından əməliyyat edə bilər', 'Saxta giriş formaları göstərə bilər', 'Səhifənin görünüşünü dəyişə bilər') +
   p('<b>Səbəb:</b> istifadəçidən gələn məlumat səhifəyə <i>təmizlənmədən</i> yazılır.') +
   code("""<!-- Zəif: ad olduğu kimi səhifəyə yazılır -->
<h1>Salam, {istifadəçinin_yazdığı_ad}</h1>

<!-- ad = <script>alert(1)</script> olsa, skript icra olunur -->""") +
   p('Yoxlama üçün ən sadə nümunə <code>alert(1)</code>-dir: pəncərə çıxırsa, kod icra olunur. Yalnız öz saytında və ya icazəli mühitdə sına.')),
  ('Reflected XSS', False, p('Zərərli məlumat URL-də və ya formada gəlir, server onu cavabda <b>dərhal əks etdirir</b>. Bazada saxlanmır. Hücumçu qurbanı hazırlanmış linkə kliklətməlidir.') +
   code("""https://sayt.az/axtar?q=<zərərli_skript>

# Server cavabı:
<p>Axtarış nəticəsi: <zərərli_skript></p>""") +
   ul('Tipik yerlər: axtarış, xəta mesajı, yönləndirmə səhifələri', 'Sosial mühəndislik tələb edir (link göndərilməlidir)', 'Qorunma: çıxışı escape et')),
  ('Stored XSS', False, p('Zərərli məlumat <b>bazaya yazılır</b> və səhifəni açan hər istifadəçiyə göstərilir. Ən təhlükəli növdür, çünki qurban heç nə klikləmir.') +
   ul('Tipik yerlər: şərhlər, profil məlumatı, forum mesajları, məhsul rəyləri', 'Bir yazı yüzlərlə istifadəçiyə təsir edə bilər', 'Admin panelində göstərilərsə, admin hesabı təhlükəyə düşə bilər') +
   code("""<!-- Zəif: |safe escape-i söndürür -->
<div class="serh">{{ serh|safe }}</div>

<!-- Düzgün: Django avtomatik escape edir -->
<div class="serh">{{ serh }}</div>""")),
  ('DOM-based XSS', False, p('DOM-based XSS-də server cavabı təmizdir, problem <b>brauzerdəki JavaScript-dədir</b>: kod URL hissəsini (məs. <code>location.hash</code>) təhlükəli şəkildə səhifəyə yazır.') +
   code("""// Zəif
document.getElementById("salam").innerHTML = location.hash.slice(1);

// Daha təhlükəsiz
document.getElementById("salam").textContent = location.hash.slice(1);""") +
   p('<b>Qayda:</b> <code>innerHTML</code>, <code>document.write</code> və <code>eval</code> əvəzinə <code>textContent</code> işlət.')),
  ('XSS-dən qorunma', False, ul('<b>Çıxış kodlaşdırması (escape):</b> <code>&lt;</code> simvolu <code>&amp;lt;</code> kimi göstərilir', '<b>CSP</b> (Content-Security-Policy) başlığı icazəli skript mənbələrini məhdudlaşdırır', '<b>HttpOnly cookie:</b> JavaScript sessiya cookie-sini oxuya bilmir', 'Giriş yoxlaması (validation) əlavə qatdır, escape-i əvəz etmir', 'Framework-un avtomatik escape-ini söndürmə') +
   code("""# Django: cookie bayraqları (settings.py)
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SECURE = True   # yalnız HTTPS

# CSP başlığı nümunəsi
Content-Security-Policy: default-src 'self'; script-src 'self'""")),
 ]),
 dict(slug='web-csrf', title='CSRF: Cross-Site Request Forgery', icon='🎭', level='middle', premium=False,
  desc='Brauzerin cookie göndərməsindən sui-istifadə: hücum ssenarisi və CSRF token, SameSite ilə qorunma.', lessons=[
  ('CSRF nədir?', True, p('CSRF hücumunda hücumçu qurbanın brauzerini <b>qurbanın xəbəri olmadan</b>, onun hesabından sorğu göndərməyə məcbur edir.') +
   p('Səbəb: brauzer sayta sorğu göndərəndə həmin sayta aid <b>cookie-ləri avtomatik əlavə edir</b>, sorğunun hansı səhifədən gəldiyindən asılı olmayaraq.') +
   code("""1. Sən bank.az-a daxil olmusan (sessiya cookie-si brauzerdədir)
2. Başqa, zərərli bir səhifəni açırsan
3. O səhifə gizli şəkildə bank.az-a köçürmə sorğusu göndərir
4. Brauzer cookie-ni özü əlavə edir, bank sorğunu sənin adından qəbul edir""")),
  ('Zəif forma nümunəsi', False, p('Vəziyyəti dəyişən əməliyyat yoxlamasız qəbul edilirsə, CSRF mümkündür:') +
   code("""# Zəif: GET ilə dəyişiklik
GET /hesab/sil?id=5

# Zəif: token olmayan POST formu
<form method="post" action="/kocur">
  <input name="mebleg" value="100">
</form>""") +
   ul('Hücumçu eyni formu öz saytında gizli yarada və avtomatik göndərə bilər', 'GET sorğuları heç vaxt məlumatı dəyişməməlidir (HTTP qaydası)', 'CSRF-də hücumçu cavabı görmür, yalnız əməliyyatı icra etdirir')),
  ('CSRF-dən qorunma', False, ul('<b>CSRF token:</b> hər forma üçün təsadüfi, hücumçunun bilmədiyi dəyər', '<b>SameSite cookie:</b> <code>Lax</code> və ya <code>Strict</code> cross-site sorğularda cookie göndərilməsini məhdudlaşdırır', 'Vəziyyət dəyişən əməliyyatlar yalnız <b>POST/PUT/DELETE</b> ilə', 'Həssas əməliyyatda parolu yenidən istə') +
   code("""<form method="post">
  {% csrf_token %}
  <button>Göndər</button>
</form>""") +
   p('Django-da CSRF qorunması default aktivdir. Tokensiz POST <b>403 Forbidden</b> cavabı alır. <code>@csrf_exempt</code>-dən yalnız zəruri hallarda istifadə et.')),
 ]),
 dict(slug='web-sqli', title='SQL Injection', icon='🗄️', level='middle', premium=False,
  desc='SQL injection-un növləri, UNION konsepti və parametrli sorğularla düzgün qorunma.', lessons=[
  ('SQL injection nədir?', True, p('SQL injection-da istifadəçi məlumatı SQL sorğusunun <b>içinə kod kimi</b> qarışır və sorğunun mənasını dəyişir.') +
   code("""sorgu = "SELECT * FROM users WHERE ad = '" + ad + "' AND parol = '" + parol + "'"

# ad = admin' --   olduqda sorğu belə olur:
SELECT * FROM users WHERE ad = 'admin' --' AND parol = ''
# -- şərhdir, parol yoxlaması sorğudan düşür""") +
   p('Nəticə: parol bilmədən giriş. Eyni səbəblə məlumat oğurlanması, dəyişdirilməsi və silinməsi də mümkün olur.')),
  ('SQL injection növləri', False, ul('<b>In-band (klassik):</b> nəticə birbaşa cavabda görünür (error-based, UNION-based)', '<b>Blind (kor):</b> nəticə görünmür, cavabın doğru/yalan davranışından nəticə çıxarılır', '<b>Time-based:</b> cavab müddətinin uzanması ilə məlumat çıxarılır', '<b>Out-of-band:</b> məlumat başqa kanaldan (məs. DNS) çıxarılır')),
  ('UNION və sütun sayı', False, p('UNION iki SELECT nəticəsini birləşdirir. Şərt: hər iki sorğunun <b>sütun sayı və tipləri</b> uyğun olmalıdır. Sütun sayı ORDER BY ilə müəyyən edilir:') +
   code("""... ORDER BY 3    -- xəta yoxdur: ən azı 3 sütun var
... ORDER BY 4    -- xəta var: cəmi 3 sütun""") +
   p('Bu məlumat zəifliyi anlamaq və <b>qorunmanı düzgün qurmaq</b> üçündür. Real sistemləri icazəsiz sınamaq qanunsuzdur.')),
  ('SQL injection-dan qorunma', False, code("""# Django ORM: təhlükəsiz
User.objects.filter(ad=ad)

# Xam SQL lazımdırsa: parametrli sorğu
cursor.execute("SELECT * FROM users WHERE ad = %s", [ad])

# Python sqlite3
cur.execute("SELECT * FROM users WHERE ad = ?", (ad,))""") +
   ul('<b>Parametrli sorğu (prepared statement)</b> əsas müdafiədir', 'Verilənlər bazası hesabına yalnız lazım olan minimum icazəni ver (least privilege)', 'Xəta mesajlarında SQL detallarını istifadəçiyə göstərmə', 'Girişin yoxlanması əlavə qatdır, əsas qorunma deyil')),
 ]),
 dict(slug='web-auth', title='Autentifikasiya və sessiya', icon='🔑', level='middle', premium=False,
  desc='Brute-force, sessiya cookie-ləri və JWT: giriş sistemlərinin ən çox görülən zəiflikləri.', lessons=[
  ('Zəif parollar və brute-force', False, ul('<b>Brute-force:</b> parolların ardıcıl sınanması', '<b>Credential stuffing:</b> başqa saytdan sızmış parol cütlərinin sınanması') +
   p('<b>Qorunma:</b> cəhd limiti (rate limiting), müvəqqəti kilid, CAPTCHA, iki mərhələli doğrulama (2FA), güclü parol siyasəti, parolların <b>hash</b> (bcrypt, argon2, PBKDF2) ilə saxlanması.') +
   code("""# Django parolu avtomatik hash edir
user.set_password("Sifre123")
# bazada: pbkdf2_sha256$...""")),
  ('Sessiya və cookie', False, ul('Sessiya ID təxmin olunmamalıdır (kifayət qədər təsadüfi)', 'Giriş etdikdən sonra sessiya ID yenilənməlidir (session fixation-dan qorunma)', '<code>HttpOnly</code>: JavaScript cookie-ni oxuya bilmir', '<code>Secure</code>: yalnız HTTPS ilə göndərilir', '<code>SameSite</code>: cross-site sorğularda göndərilməni məhdudlaşdırır', 'Çıxışda sessiya serverdə də ləğv olunmalıdır')),
  ('JWT əsasları və səhvlər', False, p('JWT üç hissədən ibarətdir: <code>header.payload.signature</code>. Payload yalnız <b>Base64URL</b> kodlanıb, şifrələnməyib, ona görə hər kəs oxuya bilər.') +
   ul('JWT-də parol və ya məxfi məlumat saxlama', 'İmzanı <b>həmişə</b> yoxla; <code>alg: none</code> qəbul etmə', 'Qısa ömürlü token + refresh token', 'Rolu client-dən gələn dəyərə görə yox, serverdə yoxla')),
 ]),
 dict(slug='web-access', title='Giriş nəzarəti və IDOR', icon='🚪', level='middle', premium=False,
  desc='Broken Access Control: başqasının məlumatına çıxış, IDOR və düzgün icazə yoxlaması.', lessons=[
  ('Broken Access Control', False, p('OWASP Top 10 (2021) siyahısında <b>1-ci yerdədir</b>. İstifadəçi icazəsi olmayan resursa və ya əməliyyata çıxış əldə edir.') +
   ul('Başqasının məlumatını görmək', 'Adi istifadəçinin admin funksiyasına girişi', 'URL və ya parametri dəyişərək icazəsiz səhifəyə keçid')),
  ('IDOR', False, code("""GET /sifaris?id=1001     # sənin sifarişindir
GET /sifaris?id=1002     # başqasının sifarişi: server yoxlamırsa, IDOR""") +
   p('<b>IDOR</b> (Insecure Direct Object Reference): obyekt identifikatoru istifadəçidən gəlir, amma obyektin həmin istifadəçiyə aid olub-olmadığı yoxlanmır.')),
  ('Düzgün icazə yoxlaması', False, code("""# Zəif
sifaris = Sifaris.objects.get(pk=id)

# Düzgün: obyekt yalnız cari istifadəçiyə aiddirsə
sifaris = get_object_or_404(Sifaris, pk=id, user=request.user)""") +
   ul('Hər sorğuda icazəni <b>serverdə</b> yoxla (düyməni gizlətmək qorunma deyil)', 'Default olaraq qadağan et (deny by default)', 'Təxmin olunmayan identifikatorlar (UUID) əlavə qatdır, əsas qorunma deyil')),
 ]),
 dict(slug='web-injection', title='Command Injection və Path Traversal', icon='⚠️', level='advanced', premium=True,
  desc='Sistem əmrinə və fayl yoluna məlumat qarışması: zəifliklər, nümunələr və təhlükəsiz kodlaşdırma.', lessons=[
  ('Command injection', True, p('Tətbiq istifadəçi məlumatını sistem əmrinə daxil edirsə, hücumçu əlavə əmr əlavə edə bilər.') +
   code("""# Zəif (Python)
import os
os.system("ping " + host)

# host = "8.8.8.8; whoami"  → shell ikinci əmri də işlədir""") +
   p('Səbəb: məlumat shell tərəfindən <b>kod kimi</b> şərh olunur.')),
  ('Command injection-dan qorunma', False, code("""# Düzgün: shell olmadan, arqumentlər siyahı kimi
import subprocess
subprocess.run(["ping", "-c", "1", host], check=True)""") +
   ul('<code>shell=True</code>-dan qaç', 'İcazə siyahısı (allowlist) ilə yoxla: yalnız IP formatı', 'Mümkünsə sistem əmri əvəzinə kitabxana funksiyası işlət')),
  ('Path traversal', False, code("""GET /fayl?ad=hesabat.pdf
GET /fayl?ad=../../etc/passwd    # bir qovluq yuxarı çıxmağa cəhd""") +
   p('Qorunma: yolu normallaşdır və yalnız icazəli qovluq daxilində olduğunu yoxla.') +
   code("""from pathlib import Path
baza = Path("/var/app/fayllar").resolve()
hedef = (baza / ad).resolve()
if baza not in hedef.parents:
    raise PermissionError""")),
  ('Fayl yükləmə təhlükələri', False, ul('Uzantı və MIME tipini yoxla, yalnız icazə siyahısındakıları qəbul et', 'Faylı təsadüfi adla, icra edilə bilməyən qovluqda saxla', 'Fayl ölçüsünü məhdudlaşdır', 'Yüklənən faylı heç vaxt server tərəfində icra etmə')),
 ]),
 dict(slug='web-serverside', title='SSRF, Clickjacking və başlıqlar', icon='🛰️', level='advanced', premium=True,
  desc='SSRF, clickjacking, təhlükəsizlik başlıqları (CSP, HSTS) və CORS əsasları.', lessons=[
  ('SSRF', True, p('SSRF-də server istifadəçinin verdiyi URL-ə <b>özü sorğu göndərir</b>. Hücumçu serveri daxili şəbəkəyə (məs. <code>http://127.0.0.1/admin</code>) yönləndirə bilər.') +
   ul('Daxili xidmətlərə və bulud metadata ünvanlarına çıxış riski', 'Qorunma: URL icazə siyahısı, daxili IP aralıqlarını blokla, yönləndirmələri (redirect) izləmə')),
  ('Clickjacking', False, p('Hücumçu sənin saytını görünməz <code>iframe</code>-də başqa səhifənin üstünə qoyur və istifadəçi bilmədən düymələrinə basır.') +
   code("""X-Frame-Options: DENY
# və ya CSP ilə:
Content-Security-Policy: frame-ancestors 'none'""")),
  ('Təhlükəsizlik başlıqları', False, ul('<b>Content-Security-Policy</b>: icazəli məzmun mənbələri', '<b>Strict-Transport-Security (HSTS)</b>: brauzeri HTTPS-ə məcbur edir', '<b>X-Content-Type-Options: nosniff</b>: MIME tipinin təxmin edilməsini söndürür', '<b>X-Frame-Options</b>: iframe-də göstərilməni məhdudlaşdırır', '<b>Referrer-Policy</b>: göndərilən istinad məlumatını azaldır') +
   code("""# Django (settings.py)
SECURE_HSTS_SECONDS = 31536000
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = "DENY\"""")),
  ('CORS əsasları', False, p('Brauzerin <b>Same-Origin Policy</b> qaydası bir saytın skriptinin başqa mənşədən cavab oxumasını məhdudlaşdırır. CORS bu məhdudiyyəti nəzarətli şəkildə yumşaldır.') +
   ul('<code>Access-Control-Allow-Origin: *</code> həssas API-lərdə təhlükəlidir', 'Yalnız etibarlı mənşələri siyahıya al', 'Cookie ilə sorğularda <code>*</code> işləməz və olmamalıdır')),
 ]),
]


def labs():
    f = lambda t: f'CYBERIT{{{t}}}'
    ck = b64u(json.dumps({'user': 'aysel', 'admin': False}, separators=(',', ':')))
    jwt = '.'.join([b64u('{"alg":"HS256","typ":"JWT"}'), b64u('{"sub":"leyla","role":"editor","exp":1893456000}'), 'imza'])
    en = ' (ingilis dilində, kiçik hərflərlə)'
    L = [
     ('owasp-birinci', 'OWASP birincisi', 'easy', 10, False, p('OWASP Top 10 (2021) siyahısında 1-ci yerdə <b>Broken ___ Control</b> durur. Boşluğu doldur' + en + '. Flag: <code>CYBERIT{söz}</code>'), 'Kimin nəyə çıxışı olduğunu yoxlayan nəzarət.', f('access')),
     ('xss-reflected', 'XSS növü 1', 'easy', 10, False, p('Zərərli kod URL parametrindən gəlir, serverdə saxlanmır və cavabda dərhal əks olunur. Bu hansı XSS növüdür?' + en), 'Əks etdirmə = reflection.', f('reflected')),
     ('xss-stored', 'XSS növü 2', 'easy', 10, False, p('Zərərli şərh bazaya yazılır və səhifəni açan hər kəsə göstərilir. Bu hansı XSS növüdür?' + en), 'Saxlanılır = stored.', f('stored')),
     ('xss-dom', 'XSS növü 3', 'medium', 15, False, p('Server cavabı təmizdir, amma JavaScript <code>location.hash</code> dəyərini səhifəyə təhlükəli yazır. Bu hansı XSS növüdür? (qısa ad)' + en), 'Səhifənin obyekt modeli: D.O.M.', f('dom')),
     ('xss-innerhtml', 'Təhlükəli xassə', 'medium', 20, False, p('Bu kod zəifdir:') + code('el.innerHTML = location.hash.slice(1);') + p('Təhlükəsiz əvəzedici olan xassənin adı? (<code>text...</code> ilə başlayır)' + en), 'textContent.', f('textcontent')),
     ('xss-escape', 'Avtomatik müdafiə', 'medium', 20, False, p('Django şablonunda <code>{{ ad }}</code> yazanda xüsusi simvollar (<code>&lt;</code>, <code>&gt;</code>) avtomatik olaraq nə edilir? (bir söz)' + en), 'Çıxışın kodlaşdırılması.', f('escape')),
     ('xss-httponly', 'Cookie qoruması', 'medium', 25, False, p('JavaScript-in sessiya cookie-sini oxumasını qadağan edən cookie bayrağının adı?' + en), 'Yalnız HTTP üçün.', f('httponly')),
     ('xss-csp', 'Başlıq müdafiəsi', 'medium', 30, False, p('İcazəli skript mənbələrini məhdudlaşdıran HTTP başlığının tam adı? (defislə)' + en), 'Məzmun təhlükəsizliyi siyasəti.', f('content-security-policy')),
     ('csrf-ad', 'CSRF açılışı', 'easy', 10, False, p('CSRF: Cross-Site Request ______. Boşluğu doldur' + en), 'Saxtakarlıq.', f('forgery')),
     ('csrf-403', 'Tokensiz POST', 'medium', 20, False, p('Django-da <code>{% csrf_token %}</code> olmayan POST formu göndərilsə, server hansı HTTP status kodunu qaytarır? (rəqəm)'), 'Forbidden.', f('403')),
     ('csrf-samesite', 'SameSite', 'medium', 25, False, p('SameSite cookie atributunun ən sərt dəyəri hansıdır (Lax-dan da sərt)?' + en), 'Lax / ... / None.', f('strict')),
     ('csrf-metod', 'Düzgün metod', 'medium', 20, False, p('Hesabı silmək kimi vəziyyəti dəyişən əməliyyat <b>GET</b> ilə yox, hansı HTTP metodu ilə olmalıdır? (ən çox işlənən)' + en), 'Form göndərmək üçün işlənir.', f('post')),
     ('sqli-setir', 'Zəif sətir', 'easy', 15, False, p('Aşağıdakı kodda SQL injection-a səbəb olan sətrin <b>nömrəsi</b> hansıdır?') + code('1  def giris(ad, parol):\n2      cur = db.cursor()\n3      q = "SELECT * FROM users WHERE ad=\'" + ad + "\' AND parol=\'" + parol + "\'"\n4      cur.execute(q)\n5      return cur.fetchone()'), 'Sətirləri birləşdirən sətir.', f('3')),
     ('sqli-serh', 'İki tire', 'medium', 20, False, p('SQL-də <code>--</code> işarəsindən sonrakı hissə nə sayılır? (bir söz)' + en), 'Kodda # kimi.', f('comment')),
     ('sqli-qorunma', 'Əsas müdafiə', 'medium', 20, False, p('SQL injection-a qarşı əsas müdafiə ______ sorğulardır (<code>cursor.execute("... %s", [ad])</code>). Boşluğu doldur (bir söz, <b>p</b> ilə başlayır)' + en), 'Parametrli = parameterized.', f('parameterized')),
     ('sqli-sutun', 'Sütun sayı', 'medium', 25, False, p('Sınaqda <code>ORDER BY 3</code> xəta vermədi, <code>ORDER BY 4</code> xəta verdi. Sorğu <b>neçə sütun</b> qaytarır?'), 'Xəta olmayan ən böyük rəqəm.', f('3')),
     ('auth-ratelimit', 'Cəhd limiti', 'easy', 15, False, p('Çoxlu parol cəhdini məhdudlaşdırmaq üçün istifadə olunan texnikanın adı? (iki söz, defislə)' + en), 'Rate ... limiting.', f('rate-limiting')),
     ('auth-cookie', 'Cookie oxu', 'medium', 25, False, p('Brauzer cookie-si belədir (Base64):') + code(ck) + p('Dekod et. <code>admin</code> sahəsinin dəyəri nədir? (true/false)'), 'Base64 dekoder. Nəticə: client-dən gələn məlumata etibar etmə!', f('false')),
     ('auth-jwt', 'JWT payload', 'medium', 30, False, p('Bu JWT-nin payload hissəsini (ortadakı) Base64URL ilə aç:') + code(jwt) + p('<code>role</code> dəyəri nədir?' + en), 'İkinci hissə. Nöqtələrlə 3 hissədir.', f('editor')),
     ('idor-ad', 'ID dəyişdirmə', 'medium', 25, False, p('<code>/sifaris?id=1001</code> sənindir, <code>id=1002</code> başqasının sifarişini göstərir və server yoxlamır. Zəifliyin qısa adı? (4 hərf)' + en), 'Insecure Direct Object Reference.', f('idor')),
     ('clickjacking-header', 'iframe qadağası', 'medium', 25, False, p('Saytın başqa səhifədə <code>iframe</code> içində göstərilməsini qadağan edən köhnə başlıq? (defislə)' + en), 'X-Frame-...', f('x-frame-options')),
     ('hsts-ad', 'HTTPS məcburiyyəti', 'medium', 25, False, p('<b>Strict-Transport-Security</b> başlığının qısaltması? (4 hərf)' + en), 'HTTP Strict Transport Security.', f('hsts')),
     ('cmdi-ad', 'Əmr qarışması', 'medium', 25, False, p('<code>os.system("ping " + host)</code> kodunda <code>host = "8.8.8.8; whoami"</code> əlavə əmr işlədir. Zəifliyin adı? (defislə)' + en), 'Command ...', f('command-injection')),
     ('path-traversal', 'Yuxarı qovluq', 'hard', 40, True, p('<code>/fayl?ad=../../etc/passwd</code> sorğusu ilə icazəsiz fayl oxumağa cəhd edilir. Bu zəifliyin adı? (defislə)' + en), 'Yolda gəzmək.', f('path-traversal')),
     ('ssrf-ad', 'Daxili sorğu', 'hard', 50, True, p('Server istifadəçinin verdiyi URL-ə sorğu göndərir və hücumçu <code>http://127.0.0.1/admin</code> ünvanını verir. Zəifliyin qısaltması? (4 hərf)' + en), 'Server-Side Request Forgery.', f('ssrf')),
    ]
    return L


PATHS = [
 ('kiber-yolu', 'Kibertəhlükəsizlik: sıfırdan peşəkara', '🚀', 'Heç nə bilmədən başla, etik haker səviyyəsinə çat.', 'green', [
   (1, 'Linux əmrləri', 'Terminalı öyrən: hər kiber mütəxəssisin əsas aləti.', 'linux-emrleri', '', ''),
   (1, 'Şəbəkə əsasları', 'IP, DNS, portlar və protokollar.', 'sebeke-esaslari', '', ''),
   (1, 'Kibertəhlükəsizliyin əsasları', 'CIA üçlüyü, parollar və fişinq.', 'kiber-esaslar', '', ''),
   (2, 'Python başlanğıc', 'Təhlükəsizlik alətlərini yazmaq üçün baza.', 'python-baslangic', '', ''),
   (2, 'Kriptoqrafiya tapşırıqları', 'Kodlama və şifrələmə laboratoriyası.', None, '/labs/?cat=crypto', 'Tapşırıqlara keç'),
   (2, 'Veb təhlükəsizlik: OWASP', 'Ən çox görülən veb zəifliklərinə ümumi baxış.', 'veb-tehlukesizlik-kursu', '', ''),
   (2, 'XSS', 'Reflected, Stored və DOM XSS.', 'web-xss', '', ''),
   (2, 'SQL Injection', 'Növləri və düzgün qorunma.', 'web-sqli', '', ''),
   (3, 'Etik hakerlik', 'Kəşfiyyat, zəiflik qiymətləndirməsi, hesabat.', 'etik-hakerlik', '', ''),
   (3, 'Python ilə kibertəhlükəsizlik', 'Port skaneri, hash və parol alətləri.', 'python-kiber-kursu', '', ''),
   (3, 'Veb laboratoriya', 'Bütün veb təhlükəsizlik tapşırıqları.', None, '/labs/?cat=web', 'Laboratoriyaya keç'),
 ]),
 ('veb-yolu', 'Veb təhlükəsizlik ustası', '🕸️', 'OWASP-dan başlayıb XSS, CSRF, SQLi və SSRF-ə qədər.', 'cyan', [
   (1, 'Kibertəhlükəsizliyin əsasları', 'Təməl anlayışlar.', 'kiber-esaslar', '', ''),
   (1, 'Veb təhlükəsizlik: OWASP', 'Ümumi baxış və OWASP Top 10.', 'veb-tehlukesizlik-kursu', '', ''),
   (2, 'XSS', 'Üç növ XSS və qorunma.', 'web-xss', '', ''),
   (2, 'CSRF', 'Cookie sui-istifadəsi və token qorunması.', 'web-csrf', '', ''),
   (2, 'SQL Injection', 'Parametrli sorğular.', 'web-sqli', '', ''),
   (2, 'Autentifikasiya və sessiya', 'Brute-force, cookie və JWT.', 'web-auth', '', ''),
   (3, 'Giriş nəzarəti və IDOR', 'Broken Access Control.', 'web-access', '', ''),
   (3, 'Command Injection və Path Traversal', 'İrəli səviyyə zəifliklər.', 'web-injection', '', ''),
   (3, 'SSRF, Clickjacking və başlıqlar', 'Server tərəfi və HTTP başlıqları.', 'web-serverside', '', ''),
   (3, 'Veb laboratoriya', 'Bilikləri tapşırıqlarla möhkəmləndir.', None, '/labs/?cat=web', 'Laboratoriyaya keç'),
 ]),
 ('python-yolu', 'Python proqramçı yolu', '🐍', 'Sıfırdan avtomatlaşdırmaya və təhlükəsizlik skriptlərinə.', 'gold', [
   (1, 'Python başlanğıc', 'Dəyişənlər, şərtlər, funksiyalar.', 'python-baslangic', '', ''),
   (1, 'Brauzerdə kod yaz', 'Redaktorda sərbəst təcrübə et.', None, '/python/', 'Redaktoru aç'),
   (2, 'SQL başlanğıc', 'Verilənlər bazası ilə işləmək.', 'sql-baslangic', '', ''),
   (2, 'Python ilə avtomatlaşdırma', 'Fayllar, HTTP sorğuları, skriptlər.', 'python-avtomatlasdirma', '', ''),
   (3, 'Python ilə kibertəhlükəsizlik', 'Təhlükəsizlik alətləri yaz.', 'python-kiber-kursu', '', ''),
 ]),
 ('linux-yolu', 'Linux və şəbəkə administratoru', '🐧', 'Terminaldan serverə: IT-nin əsas bacarıqları.', 'violet', [
   (1, 'Linux əsasları', 'Terminal, fayl sistemi və icazələr.', 'linux-esaslari', '', ''),
   (1, 'Linux əmrləri (Kali)', 'Real ekran görüntüləri ilə əmrlər.', 'linux-emrleri', '', ''),
   (2, 'Linux laboratoriyası', 'Əmrləri tapşırıqlarla sına.', None, '/labs/?cat=linux', 'Tapşırıqlara keç'),
   (2, 'Şəbəkə əsasları', 'IP, DNS və portlar.', 'sebeke-esaslari', '', ''),
   (3, 'SQL başlanğıc', 'Serverdə məlumatla işləmək.', 'sql-baslangic', '', ''),
 ]),
]


class Command(BaseCommand):
    help = 'Veb təhlükəsizlik kursları, laboratoriya və öyrənmə yollarını yaradır'

    def handle(self, *a, **k):
        sec = Section.objects.filter(slug='veb-tehlukesizlik').first()
        for c in COURSES:
            course, _ = Course.objects.update_or_create(slug=c['slug'], defaults=dict(
                title=c['title'], description=c['desc'], icon=c['icon'], level=c['level'], is_premium=c['premium']))
            for n, (title, free, html) in enumerate(c['lessons'], 1):
                Lesson.objects.update_or_create(course=course, order=n, defaults=dict(title=title, content=html, is_free_preview=free))
            if sec:
                sec.courses.add(course)
            self.stdout.write('course ' + c['slug'])
        for slug, title, diff, pts, prem, desc, hint, flag in labs():
            Challenge.objects.update_or_create(slug=slug, defaults=dict(
                title=title, category='web', difficulty=diff, points=pts, is_premium=prem, description=desc, hint=hint, flag=flag))
        self.stdout.write(f'web labs: {len(labs())}')
        for i, (slug, title, icon, tag, acc, steps) in enumerate(PATHS, 1):
            path, _ = Path.objects.update_or_create(slug=slug, defaults=dict(title=title, icon=icon, tagline=tag, accent=acc, order=i))
            path.steps.all().delete()
            for n, (stage, st, text, cslug, link, label) in enumerate(steps, 1):
                Step.objects.create(path=path, order=n, stage=stage, title=st, text=text, link=link, link_label=label,
                                    course=Course.objects.filter(slug=cslug).first() if cslug else None)
            self.stdout.write('path ' + slug)
        self.stdout.write('MORE DONE')
