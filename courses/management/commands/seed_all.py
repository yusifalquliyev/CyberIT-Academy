import base64
import codecs
from django.core.management import call_command
from django.core.management.base import BaseCommand
from courses.models import Course, Lesson, Challenge
from sections.models import Section


def p(t): return f'<p>{t}</p>'
def h(t): return f'<h3>{t}</h3>'
def code(s): return '<pre><code>' + s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;') + '</code></pre>'
def ul(*items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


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

COURSES = [
 dict(slug='linux-esaslari', title='Linux əsasları', icon='🐧', level='beginner', premium=False, sec='linux',
  desc='Terminal, fayl sistemi və icazələr: hər IT mütəxəssisinin bilməli olduğu əsaslar.', lessons=[
  ('Terminal nədir?', False, p('Terminal kompüteri mətn əmrləri ilə idarə etmə yoludur. Serverlərin böyük əksəriyyəti yalnız terminalla idarə olunur.') + code('pwd        # hazırkı qovluq\nls -la     # faylların siyahısı (gizlilər də)\ncd /etc    # qovluğa keç\ncd ..      # bir səviyyə yuxarı') + p('<b>Məsləhət:</b> Tab düyməsi əmri və fayl adını avtomatik tamamlayır.')),
  ('Fayl və qovluq əmrləri', False, p('Fayllarla işləmək üçün ən çox istifadə olunan əmrlər:') + code('mkdir layihe        # qovluq yarat\ntouch qeyd.txt      # boş fayl yarat\ncp qeyd.txt ehtiyat.txt\nmv ehtiyat.txt arxiv/\nrm qeyd.txt         # sil (geri qaytarmaq olmur!)\ncat qeyd.txt        # məzmunu göstər')),
  ('İcazələr (chmod)', False, p('Hər faylın üç icazə qrupu var: <b>sahib</b>, <b>qrup</b>, <b>digərləri</b>. Hər qrup üçün r (oxu=4), w (yaz=2), x (icra=1).') + code('ls -l skript.sh\n-rwxr-xr-- 1 user user 120 skript.sh\n\nchmod 754 skript.sh   # sahib=7 (rwx), qrup=5 (r-x), digər=4 (r--)') + p('Təhlükəsizlik qaydası: faylara yalnız lazım olan minimum icazəni ver.')),
 ]),
 dict(slug='sebeke-esaslari', title='Şəbəkə əsasları', icon='🌐', level='beginner', premium=False, sec='sebekeler',
  desc='IP, DNS, portlar və protokollar: internetin necə işlədiyini başa düş.', lessons=[
  ('IP ünvan və DNS', False, p('Hər cihazın şəbəkədə <b>IP ünvanı</b> var (məs. 192.168.1.10). İnsanlar ad yadda saxlayır, kompüterlər rəqəm, bu çevirməni <b>DNS</b> edir.') + code('nslookup example.com\nping example.com') + p('DNS "internetin telefon kitabçası"dır. Saxta DNS cavabı (DNS spoofing) istifadəçini saxta saytlara yönləndirə bilər.')),
  ('Port və protokollar', False, p('IP ünvan binanı, <b>port</b> isə mənzili göstərir. Məşhur portlar:') + ul('22: SSH (uzaqdan idarəetmə)', '53: DNS', '80: HTTP', '443: HTTPS (şifrələnmiş veb)', '3306: MySQL') + p('Açıq port = potensial giriş qapısı. Lazımsız portları bağlamaq təhlükəsizliyin ilk qaydasıdır.')),
  ('ping və traceroute', False, p('<b>ping</b> cihazın əlçatan olub-olmadığını yoxlayır, <b>traceroute</b> paketin hansı düyünlərdən keçdiyini göstərir.') + code('ping 8.8.8.8\ntracert google.com    # Windows\ntraceroute google.com # Linux/Mac') + p('Cavab müddəti (ms) nə qədər azdırsa, bağlantı bir o qədər sürətlidir.')),
 ]),
 dict(slug='sql-baslangic', title='SQL başlanğıc', icon='🗄️', level='beginner', premium=False, sec='sql',
  desc='Verilənlər bazasından məlumat çəkmək: SELECT, WHERE və JOIN.', lessons=[
  ('SELECT ilə məlumat çək', False, p('SQL verilənlər bazası ilə danışmaq dilidir. Ən əsas əmr <b>SELECT</b>-dir.') + code("SELECT ad, soyad FROM istifadeciler;\nSELECT * FROM istifadeciler;  -- bütün sütunlar")),
  ('WHERE və ORDER BY', False, p('Nəticələri filtrləmək və sıralamaq:') + code("SELECT ad FROM istifadeciler\nWHERE yas >= 18\nORDER BY ad ASC\nLIMIT 10;")),
  ('JOIN: cədvəlləri birləşdir', False, p('Məlumat çox vaxt bir neçə cədvələ bölünür. <b>JOIN</b> onları ortaq açarla birləşdirir.') + code("SELECT i.ad, s.mebleg\nFROM istifadeciler i\nJOIN sifarisler s ON s.istifadeci_id = i.id;")),
 ]),
 dict(slug='kiber-esaslar', title='Kibertəhlükəsizliyin əsasları', icon='🛡️', level='beginner', premium=False, sec='kiber',
  desc='Təhdidlər, güclü parol və fişinq: hər istifadəçinin bilməli olduğu əsaslar.', lessons=[
  ('CIA üçlüyü', False, p('Təhlükəsizliyin üç sütunu:') + ul('<b>Məxfilik (Confidentiality):</b> məlumatı yalnız icazəli şəxs görür', '<b>Bütövlük (Integrity):</b> məlumat icazəsiz dəyişdirilmir', '<b>Əlçatanlıq (Availability):</b> lazım olanda sistem işləyir') + p('Hər təhlükəsizlik qərarı bu üç prinsipdən birinə toxunur.')),
  ('Güclü parol və 2FA', False, p('Güclü parol uzun olur (12+ simvol), təxmin olunmur və <b>hər sayt üçün fərqlidir</b>.') + ul('Parol meneceri istifadə et', 'Mümkün olan hər yerdə iki mərhələli doğrulamanı (2FA) aç', 'Doğum tarixi, ad, "123456" kimi parollardan qaç') + p('Parol sızsa, 2FA hesabını hələ də qoruyur.')),
  ('Fişinqi tanı', False, p('Fişinq saxta mesajla sənin parolunu və ya pulunu almağa çalışır. Əlamətlər:') + ul('Təcili tələb: "Hesabın 1 saata bağlanacaq!"', 'Göndərənin ünvanı bir hərf fərqlidir (bank0f.com)', 'Şübhəli keçid: üzərinə apar və real ünvana bax', 'Gözlənilməz əlavə fayl') + p('Qayda: şübhə varsa, keçidə basma. Saytı özün brauzerə yazıb aç.')),
 ]),
 dict(slug='veb-tehlukesizlik-kursu', title='Veb təhlükəsizlik', icon='🕸️', level='middle', premium=False, sec='veb-tehlukesizlik',
  desc='OWASP Top 10, XSS və SQL injection: veb tətbiqlər necə hücuma məruz qalır və necə qorunur.', lessons=[
  ('OWASP Top 10', False, p('<b>OWASP</b> veb təhlükəsizliyi üzrə qeyri-kommersiya təşkilatıdır. Onun "Top 10" siyahısı ən geniş yayılmış zəifliklərdir: zəif giriş nəzarəti, injection, kriptoqrafik səhvlər, təhlükəsiz olmayan dizayn və s.') + p('Developer üçün qayda: istifadəçidən gələn <b>hər məlumata etibar etmə</b>.')),
  ('XSS: Cross-Site Scripting', False, p('XSS-də hücumçu saytın səhifəsinə zərərli skript yeridir və o, digər istifadəçilərin brauzerində işləyir. Zəif kod nümunəsi (istifadəçi mətnini olduğu kimi göstərir):') + code('<div>Salam, <script>alert(1)</script></div>') + p('<b>Qorunma:</b> çıxışı həmişə <i>escape</i> et (Django şablonları bunu avtomatik edir) və <code>|safe</code>-i yalnız etibarlı məzmunda işlət.')),
  ('SQL injection və qorunma', False, p('Hücumçu giriş xanasına SQL kodu yazıb sorğunu dəyişdirir. Təhlükəli yol: sətirləri birləşdirmək.') + code("# YANLIŞ\nsorgu = \"SELECT * FROM users WHERE ad = '\" + ad + \"'\"\n\n# DÜZGÜN: parametrli sorğu\ncursor.execute('SELECT * FROM users WHERE ad = ?', (ad,))") + p('Parametrli sorğularda verilən məlumat heç vaxt kod kimi icra olunmur.')),
 ]),
 dict(slug='etik-hakerlik', title='Etik hakerlik', icon='🎯', level='advanced', premium=True, sec='etik-hakerlik-bolmesi',
  desc='Qanuni çərçivədə sızma testi: kəşfiyyat, zəiflik qiymətləndirməsi və peşəkar hesabat.', lessons=[
  ('Etik hakerlik nədir?', True, p('Etik haker sistemin sahibinin <b>yazılı icazəsi</b> ilə zəiflikləri axtarır ki, onlar pislərdən əvvəl tapılıb bağlansın.') + ul('İcazəsiz sistemə girmək qanunsuzdur', 'Əhatə dairəsi (scope) əvvəlcədən razılaşdırılır', 'Tapılan məlumat məxfi saxlanır') + p('Bu kurs yalnız öz laboratoriyanda və ya icazəli mühitdə tətbiq üçündür.')),
  ('Kəşfiyyat: Nmap əsasları', False, p('Kəşfiyyat sızma testinin ilk mərhələsidir: hansı cihazlar və açıq portlar var? <b>Nmap</b> bunun standart aləti.') + code('nmap 192.168.56.101           # əsas skan\nnmap -sV 192.168.56.101        # xidmət versiyalarını təyin et\nnmap -p 1-1000 192.168.56.101  # port aralığı') + p('Yalnız öz virtual maşınında (məs. VirtualBox) və ya icazən olan hədəfdə skan et.')),
  ('Zəifliklərin qiymətləndirilməsi', False, p('Tapılan zəifliklər eyni dərəcədə təhlükəli deyil. <b>CVSS</b> bal sistemi (0-10) onları sıralayır:') + ul('0.1-3.9: Aşağı', '4.0-6.9: Orta', '7.0-8.9: Yüksək', '9.0-10: Kritik') + p('Prioritet: kritik və asan istismar olunan zəifliklər birinci bağlanır.')),
  ('Peşəkar hesabat yazmaq', False, p('Sızma testinin dəyəri hesabatdadır. Yaxşı hesabatda:') + ul('Qısa icraçı xülasə (texniki olmayan rəhbərlik üçün)', 'Hər zəiflik: təsvir, risk dərəcəsi, sübut', 'Aydın düzəliş tövsiyəsi', 'Təkrar yoxlama planı')),
 ]),
 dict(slug='python-baslangic', title='Python başlanğıc', icon='🐍', level='beginner', premium=False, sec='python-esaslari',
  desc='Sıfırdan Python: dəyişənlər, şərtlər, dövrlər və funksiyalar.', lessons=[
  ('Dəyişənlər və tiplər', False, p('Dəyişən məlumatı saxlayan addır. Python tipi avtomatik təyin edir.') + code('ad = "Aysel"      # str\nyas = 25          # int\nboy = 1.68        # float\naktiv = True      # bool\nprint(f"{ad}, {yas} yaşında")')),
  ('Şərtlər və dövrlər', False, p('Proqramın qərar verməsi və təkrarlaması:') + code('if yas >= 18:\n    print("Yetkin")\nelse:\n    print("Yetkin deyil")\n\nfor i in range(5):\n    print(i)          # 0-dan 4-ə qədər')),
  ('Funksiyalar', False, p('Funksiya təkrarlanan kodu bir ada yığır.') + code('def salamla(ad):\n    return f"Salam, {ad}!"\n\nprint(salamla("Orxan"))') + p('Yaxşı funksiya bir iş görür və aydın adı olur.')),
  ('Siyahılar və lüğətlər', False, p('Siyahı (list) bir neçə dəyəri saxlayır, lüğət (dict) isə açar-dəyər cütləri.') + code('meyveler = ["alma", "armud", "gilas"]\nmeyveler.append("nar")\nfor m in meyveler:\n    print(m.upper())\n\nsex = {"ad": "Leyla", "yas": 22}\nprint(sex["ad"])\nprint(len(meyveler))') + p('<b>Sına:</b> kodu dəyiş: siyahıya özün sevdiyin meyvəni əlavə et.')),
  ('Tapşırıq: öz proqramını yaz', False, p('İndi sənin növbəndir! Aşağıdakı redaktorda <code>TODO</code> hissəsini tamamla:') + ul('1-dən 10-a qədər ədədlərin cəmini hesabla', 'Cəmi ekrana çap et: <code>Cəm: 55</code>', 'Bonus: yalnız cüt ədədlərin cəmini hesabla') + code('cem = 0\nfor i in range(1, 11):\n    # TODO: i-ni cem-ə əlavə et\n    pass\n\nprint("Cəm:", cem)') + p('<b>İpucu:</b> <code>cem += i</code> yaza bilərsən.')),
 ]),
 dict(slug='python-avtomatlasdirma', title='Python ilə avtomatlaşdırma', icon='⚙️', level='middle', premium=False, sec='avtomatlasdirma',
  desc='Fayllarla işləmək, veb sorğuları və təkrarlanan işləri skriptə çevirmək.', lessons=[
  ('Fayllarla işləmək', False, p('Faylı oxumaq və yazmaq üçün <code>with</code> istifadə et, o, faylı özü bağlayır.') + code('with open("qeyd.txt", "w", encoding="utf-8") as f:\n    f.write("Salam\\n")\n\nwith open("qeyd.txt", encoding="utf-8") as f:\n    print(f.read())')),
  ('HTTP sorğuları', False, p('<code>requests</code> kitabxanası ilə veb-dən məlumat çək (əvvəl <code>pip install requests</code>).') + code('import requests\n\nr = requests.get("https://api.github.com")\nprint(r.status_code)   # 200 = uğurlu\nprint(r.json().keys())')),
  ('Əmr sətri skripti (argparse)', False, p('Skriptinə terminaldan parametr ötür:') + code('import argparse\n\nap = argparse.ArgumentParser()\nap.add_argument("ad")\nargs = ap.parse_args()\nprint("Salam,", args.ad)\n\n# python skript.py Leyla')),
 ]),
 dict(slug='python-kiber-kursu', title='Python ilə kibertəhlükəsizlik', icon='🕵️', level='advanced', premium=True, sec='python-kiber',
  desc='Port skaneri, hash yoxlayıcı və parol analizatoru: təhlükəsizlik alətlərini özün yaz.', lessons=[
  ('Təhlükəsizlikdə niyə Python?', True, p('Python sadə sintaksisi və zəngin kitabxanaları ilə təhlükəsizlik mütəxəssislərinin sevimli dilidir: tez prototip, avtomatlaşdırma, log təhlili, skan alətləri.') + p('Bu kursda yazdığımız alətlər <b>yalnız öz sistemində və ya icazə ilə</b> işlədilməlidir.')),
  ('Sadə port skaneri', False, p('Port açıqdırsa, TCP bağlantısı uğurla qurulur. Yalnız <code>127.0.0.1</code> (öz kompüterin) üzərində sına:') + code('import socket\n\nhost = "127.0.0.1"\nfor port in (22, 80, 443, 8000):\n    s = socket.socket()\n    s.settimeout(0.5)\n    acik = s.connect_ex((host, port)) == 0\n    print(port, "açıq" if acik else "bağlı")\n    s.close()')),
  ('Hash yoxlayıcı', False, p('Hash faylın "barmaq izi"dir. Faylın dəyişdirilmədiyini yoxlamaq üçün istifadə olunur.') + code('import hashlib\n\ndef sha256_fayl(yol):\n    h = hashlib.sha256()\n    with open(yol, "rb") as f:\n        for blok in iter(lambda: f.read(8192), b""):\n            h.update(blok)\n    return h.hexdigest()\n\nprint(sha256_fayl("qeyd.txt"))')),
  ('Parol gücü analizatoru', False, p('Parolun gücünü sadə qaydalarla qiymətləndirək:') + code('import string\n\ndef bal(parol):\n    b = 0\n    b += len(parol) >= 12\n    b += any(c.islower() for c in parol)\n    b += any(c.isupper() for c in parol)\n    b += any(c.isdigit() for c in parol)\n    b += any(c in string.punctuation for c in parol)\n    return b  # 5 = güclü\n\nprint(bal("Salam123!Uzun_Parol"))')),
 ]),
]


def caesar(s, k):
    out = []
    for c in s:
        if c.isalpha() and c.isascii():
            base = ord('A') if c.isupper() else ord('a')
            out.append(chr((ord(c) - base + k) % 26 + base))
        else:
            out.append(c)
    return ''.join(out)


def labs():
    b64 = lambda s: base64.b64encode(s.encode()).decode()
    f = lambda t: f'CYBERIT{{{t}}}'
    L = []
    fl = f('welcome_hacker')
    L.append(('gizli-mesaj', 'Gizli mesaj', 'crypto', 'easy', 10, False,
              p('Agent sənə bu mesajı göndərdi. O, <b>Base64</b> ilə kodlanıb. Aç və flag-i tap:') + code(b64(fl)), 'Base64 dekoder axtar.', fl))
    fl = f('read_it_backwards')
    L.append(('tersine-yaz', 'Tərsinə yazılmış', 'crypto', 'easy', 10, False,
              p('Mesaj sondan əvvələ doğru yazılıb. Düzgün oxu:') + code(fl[::-1]), 'Sətri tərsinə çevir.', fl))
    fl = f('hex_is_just_bytes')
    L.append(('hex-kod', 'Hex kod', 'crypto', 'easy', 15, False,
              p('Hər bayt iki hex rəqəmlə yazılıb. ASCII-yə çevir:') + code(fl.encode().hex()), 'Hex to text çeviricisi və ya Python: bytes.fromhex(...)', fl))
    fl = f('view_source_master')
    L.append(('menbe-kodu', 'Mənbə kodunda gizli', 'web', 'easy', 15, False,
              p('Flag bu səhifədə gizlədilib, amma ekranda görünmür. Brauzerdə <b>Ctrl+U</b> ilə səhifənin mənbə koduna bax.') + f'<!-- {fl} -->', 'Mənbə kodunda HTML şərhlərini (<!-- -->) axtar.', fl))
    fl = f('linux_permissions_pro')
    L.append(('linux-icazeler', 'Fayl icazələri', 'linux', 'medium', 20, False,
              p('Faylın icazələri <b>chmod 754</b>-dür. "Digərləri" (others) qrupunun icazəsi nədir? Cavabı bu formatda yaz: <code>CYBERIT{...}</code> (məs. rw-, r-x).') , 'Rəqəmlər: r=4, w=2, x=1. 754-də son rəqəm 4-dür.', 'CYBERIT{r--}'))
    fl = f('rot13_is_not_encryption')
    L.append(('rot13', 'ROT13', 'crypto', 'medium', 25, False,
              p('Bu mətn <b>ROT13</b> ilə şifrələnib:') + code(codecs.encode(fl, 'rot13')), 'ROT13: hər hərf əlifbada 13 yer sürüşür.', fl))
    fl = f('caesar_can_be_bruteforced')
    L.append(('sezar-5', 'Sezar şifri', 'crypto', 'medium', 25, False,
              p('Mətn <b>Sezar şifri</b> ilə 5 yer irəli sürüşdürülüb. Geri qaytar:') + code(caesar(fl, 5)), 'Hər hərfi 5 yer geri çək.', fl))
    fl = f('binary_speaks')
    L.append(('ikili-kod', 'İkili kod', 'crypto', 'medium', 30, False,
              p('Hər 8 bit bir simvoldur. Mətnə çevir:') + code(' '.join(format(c, '08b') for c in fl.encode())), 'Binary to text çeviricisi və ya int(bits, 2) + chr().', fl))
    L.append(('log-tehlili', 'Log təhlili', 'forensics', 'medium', 30, False,
              p('Serverin giriş jurnalında bir IP dəfələrlə uğursuz giriş cəhdi edib (brute-force). Həmin IP-ni tap. Flag formatı: <code>CYBERIT{IP}</code>') +
              code('\n'.join(['FAILED login user=admin ip=185.220.101.7', 'OK     login user=aysel ip=10.0.0.5', 'FAILED login user=root ip=185.220.101.7',
                              'FAILED login user=aysel ip=10.0.0.5', 'FAILED login user=admin ip=185.220.101.7', 'OK     login user=orxan ip=10.0.0.9',
                              'FAILED login user=test ip=185.220.101.7'])), 'Ən çox FAILED yazılan IP-yə bax.', 'CYBERIT{185.220.101.7}'))
    fl = f('layers_of_encoding')
    L.append(('iki-qat-kod', 'İki qat kodlama', 'crypto', 'hard', 60, True,
              p('Mesaj iki dəfə Base64 ilə kodlanıb. Hər iki qatı aç:') + code(b64(b64(fl))), 'Base64-ü iki dəfə çöz.', fl))
    return L


RUNNABLE = {'python-baslangic': '*', 'python-avtomatlasdirma': [1], 'python-kiber-kursu': [4]}


class Command(BaseCommand):
    help = 'Bölmələri, kursları, dərsləri və laboratoriya tapşırıqlarını yaradır'

    def handle(self, *a, **k):
        secs = {}
        for i, (t, s, ic, tag, acc, subs) in enumerate(TREE, 1):
            top, _ = Section.objects.update_or_create(slug=s, defaults=dict(title=t, icon=ic, tagline=tag, accent=acc, order=i, parent=None))
            secs[s] = top
            for j, (st, ss, si) in enumerate(subs, 1):
                secs[ss], _ = Section.objects.update_or_create(slug=ss, defaults=dict(title=st, icon=si, accent=acc, order=j, parent=top))
        for c in COURSES:
            course, _ = Course.objects.update_or_create(slug=c['slug'], defaults=dict(
                title=c['title'], description=c['desc'], icon=c['icon'], level=c['level'], is_premium=c['premium']))
            for n, (title, free, html) in enumerate(c['lessons'], 1):
                spec = RUNNABLE.get(c['slug'])
                if spec == '*' or (spec and n in spec):
                    html = html.replace('<pre><code>', '<pre class="py"><code>')
                Lesson.objects.update_or_create(course=course, order=n, defaults=dict(title=title, content=html, is_free_preview=free))
            secs[c['sec']].courses.add(course)
            self.stdout.write('course ' + c['slug'])
        for slug, title, cat, diff, pts, prem, desc, hint, flag in labs():
            Challenge.objects.update_or_create(slug=slug, defaults=dict(
                title=title, category=cat, difficulty=diff, points=pts, is_premium=prem, description=desc, hint=hint, flag=flag))
            self.stdout.write('lab ' + slug)
        call_command('seed_linux')
        call_command('seed_more')
        call_command('seed_rooms')
        call_command('seed_deep')
        self.stdout.write('DONE')
