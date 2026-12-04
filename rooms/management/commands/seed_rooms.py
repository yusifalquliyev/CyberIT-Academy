import base64
import codecs
from django.core.management.base import BaseCommand
from rooms.models import Room, Task, Question
from courses.management.commands.seed_all import p, ul, code


def Q(t, a, h='', pts=5):
    return (t, a, h, pts)


def data():
    b = lambda s: base64.b64encode(s.encode()).decode()
    return [
     dict(slug='linux-ilk-addim', title='Linux: ilk addım', icon='🐧', diff='easy', cat='linux', minutes=20, prem=False,
      summary='Terminal, fayllar və icazələr: Linux-un əsas əmrlərini sına.', tasks=[
       ('Terminal və naviqasiya', p('Terminalda <code>pwd</code> harada olduğunu, <code>cd</code> qovluğa keçməyi, <code>ls</code> isə siyahını göstərir.') + code('pwd\ncd ..\nls -a'),
        [Q('Hazırkı qovluğun yolunu göstərən əmr hansıdır?', 'pwd', 'Print Working Directory'),
         Q('Bir qovluq yuxarı çıxmaq üçün cd-dən sonra nə yazılır?', '..', 'İki nöqtə'),
         Q('ls ilə gizli faylları da göstərmək üçün hansı parametr (tire ilə)?', '-a|ls -a', 'all sözünün ilk hərfi')]),
       ('Fayl əməliyyatları', p('<code>touch</code> fayl yaradır, <code>cp</code> kopyalayır, <code>mv</code> köçürür, <code>rm</code> silir.') + code('touch qeyd.txt\ncp qeyd.txt ehtiyat.txt\nmv ehtiyat.txt arxiv/\nrm qeyd.txt'),
        [Q('Boş fayl yaradan əmr?', 'touch'), Q('Faylı köçürən və adını dəyişən əmr?', 'mv', 'move'),
         Q('rm ilə qovluğu içindəkilərlə silmək üçün hansı hərf parametri (tiresiz)?', 'r|-r|-rf|rf|R', 'rekursiv', 8)]),
       ('İcazələr', p('Rəqəmlər: r=4, w=2, x=1. Üç qrup: sahib, qrup, digərləri.') + code('chmod 754 fayl.sh   # sahib=7 qrup=5 digərləri=4\nchmod 640 sirr.txt   # sahib=6 qrup=4 digərləri=0'),
        [Q('chmod 754-də digərlərinin (others) icazəsi hansıdır? (məs. r-x)', 'r--', '4 = r--'),
         Q('chmod 640-da qrupun icazəsi?', 'r--'),
         Q('ls -l çıxışında ilk simvol d olarsa bu nədir? (ingilis, bir söz)', 'directory|folder|dir', '', 6)]),
      ]),
     dict(slug='xss-ilk-temas', title='XSS: ilk təmas', icon='💉', diff='easy', cat='web', minutes=25, prem=False,
      summary='Reflected, Stored və DOM XSS: növləri tanı və qorunma yollarını öyrən.', tasks=[
       ('XSS nədir?', p('XSS zəifliyində hücumçu səhifəyə öz JavaScript kodunu yeridir və kod digər istifadəçilərin brauzerində işləyir.'),
        [Q('XSS-in açılışı: Cross-Site ______ (ingilis)', 'scripting'), Q('XSS hansı proqramlaşdırma dilinin kodunun yeridilməsinə əsaslanır?', 'javascript|js')]),
       ('XSS növləri', ul('<b>Reflected:</b> kod URL-də gəlir, dərhal əks olunur', '<b>Stored:</b> kod bazada saxlanır, hər ziyarətçiyə göstərilir', '<b>DOM:</b> problem brauzerdəki JavaScript-dədir'),
        [Q('URL-dən gələn və dərhal əks olunan növ?', 'reflected'), Q('Bazada saxlanıb hər ziyarətçiyə göstərilən növ?', 'stored'),
         Q('Server cavabı təmiz, problem brauzer kodunda olan növün qısa adı?', 'dom|dom-based|dom based', '', 6)]),
       ('Qorunma', ul('Çıxışı escape et', 'Cookie-yə HttpOnly bayrağı qoy', 'CSP başlığı ilə icazəli skript mənbələrini məhdudlaşdır'),
        [Q('JavaScript-in cookie oxumasını qadağan edən bayraq?', 'httponly', '', 6), Q('Django şablonunda {{ ad }} xüsusi simvolları avtomatik nə edir? (bir söz)', 'escape|escapes|escaping'),
         Q('Skript mənbələrini məhdudlaşdıran başlığın qısaltması?', 'csp|content-security-policy', '', 6)]),
      ]),
     dict(slug='sqli-ilk-temas', title='SQL Injection əsasları', icon='🗄️', diff='easy', cat='web', minutes=25, prem=False,
      summary='Sətir birləşdirmə niyə təhlükəlidir və parametrli sorğu necə qoruyur.', tasks=[
       ('Problem', p('Sorğunu sətir birləşdirməklə yaratmaq istifadəçi məlumatını koda qarışdırır.') + code("q = \"SELECT * FROM users WHERE ad = '\" + ad + \"'\""),
        [Q('Bu zəifliyin qısaltması? (ingilis, 4 hərf)', 'sqli|sql injection', 'SQL Injection'), Q('SQL-də -- işarəsi nəyi bildirir? (ingilis, bir söz)', 'comment', '', 6)]),
       ('Növlər', p('Nəticə cavabda görünməyəndə cavabın davranışından nəticə çıxarılır.'),
        [Q('Nəticəsi görünməyən növ?', 'blind|kor'), Q('ORDER BY 3 xətasızdır, ORDER BY 4 xətalıdır. Sorğu neçə sütun qaytarır?', '3', 'Xətasız olan ən böyük rəqəm', 8)]),
       ('Qorunma', p('Məlumat və kod ayrı göndərilməlidir.'),
        [Q('Əsas müdafiə: ______ sorğular (p ilə başlayır, ingilis)', 'parameterized|parametrized|prepared', '', 8), Q('Django ORM sətir birləşdirməyə nisbətən təhlükəsizdirmi? (bəli/xeyr)', 'bəli|beli|yes')]),
      ]),
     dict(slug='kodlama-ve-sifreleme', title='Kodlama və şifrələmə', icon='🔐', diff='easy', cat='crypto', minutes=25, prem=False,
      summary='Base64, ROT13, hex və hash: kodlama ilə şifrələmənin fərqini öyrən.', tasks=[
       ('Base64', p('Base64 şifrələmə deyil, kodlamadır, hər kəs aça bilər. Aç:') + code(b('Salam')) + code(b('CyberIT')),
        [Q('Birinci mətn nədir?', 'salam', 'Base64 dekoder'), Q('İkinci mətn nədir?', 'cyberit')]),
       ('ROT13 və Sezar', p('ROT13 hərfləri 13 yer sürüşdürür, Sezar şifri istənilən sayda.') + code(codecs.encode('Hello', 'rot13')),
        [Q('ROT13 mətni nədir?', 'hello'), Q('ROT13-ü iki dəfə tətbiq etsən nə baş verir? (orijinal/başqa)', 'orijinal|original', '', 6)]),
       ('Hex və ikili', p('Hex iki rəqəmlə bir baytı yazır. İkili kodda 8 bit bir simvoldur.') + code('48 69 21\n01000001'),
        [Q('48 69 21 hex-i ASCII-də nədir?', 'hi!', 'Hex to text'), Q('01000001 hansı böyük hərfdir?', 'a', '65 = A')]),
       ('Hash', p('Hash məlumatın barmaq izidir, geri çevrilmir.'),
        [Q('MD5 hash-i neçə hex simvoldur?', '32'), Q('SHA-256 hash-i neçə hex simvoldur?', '64'), Q('Hash geri qaytarıla (aşılıb orijinal tapıla) bilərmi? (bəli/xeyr)', 'xeyr|no', 'Birtərəflidir', 6)]),
      ]),
     dict(slug='sebeke-ilk-addim', title='Şəbəkə: ilk addım', icon='🌐', diff='easy', cat='network', minutes=20, prem=False,
      summary='IP, DNS, portlar və əsas şəbəkə əmrləri.', tasks=[
       ('Portlar', ul('22: SSH', '53: DNS', '80: HTTP', '443: HTTPS'),
        [Q('SSH hansı portda işləyir?', '22'), Q('HTTPS hansı portda işləyir?', '443'), Q('DNS portu?', '53')]),
       ('Əsaslar', p('<code>ping</code> əlçatanlığı yoxlayır. 192.168.x.x ünvanları özəl şəbəkə ünvanlarıdır.'),
        [Q('Cihazın əlçatanlığını yoxlayan əmr?', 'ping'), Q('DNS: Domain Name ______ (ingilis)', 'system'), Q('192.168.1.10 ictimai (public) yoxsa özəl (private) ünvandır? (ingilis)', 'private', '', 6),
         Q('HTTP-nin təhlükəsiz versiyasının adı?', 'https')]),
      ]),
     dict(slug='python-tehlukesizlik', title='Python ilə təhlükəsizlik', icon='🐍', diff='medium', cat='python', minutes=30, prem=False,
      summary='Kod oxu və nəticəni tap: Python əsasları təhlükəsizlik alətləri üçün.', tasks=[
       ('Kodu oxu', p('Kodun nəticəsini düşün, sonra <a href="/python/">Python redaktorunda</a> yoxla.') + code("print(len('cyber'))\nprint('abc'[::-1])\nprint('a,b,c'.split(',')[1])"),
        [Q("len('cyber') nəticəsi?", '5'), Q("'abc'[::-1] nəticəsi?", 'cba'), Q("'a,b,c'.split(',')[1] nəticəsi?", 'b')]),
       ('Simvollar və hash', p('<code>ord</code> simvolun kodunu, <code>chr</code> koddan simvolu verir.') + code("print(ord('A'))\nprint(chr(97))\nprint(2 ** 10)"),
        [Q("ord('A') nəticəsi?", '65', '', 6), Q('chr(97) nəticəsi?', 'a', '', 6), Q('2 ** 10 nəticəsi?', '1024'), Q('SHA-256 hexdigest() neçə simvoldur?', '64', '', 8)]),
      ]),
     dict(slug='veb-hucumlar-anatomiyasi', title='Veb hücumların anatomiyası', icon='🛰️', diff='hard', cat='web', minutes=40, prem=True,
      summary='CSRF, IDOR və SSRF: üç əsas zəifliyin mexanikası və qorunması.', tasks=[
       ('CSRF', p('CSRF brauzerin cookie-ni avtomatik göndərməsindən istifadə edir.'),
        [Q('CSRF-i əngəlləyən təsadüfi dəyər: ____ token (ingilis, 4 hərf)', 'csrf'), Q('SameSite-ın ən sərt dəyəri?', 'strict', '', 8)]),
       ('IDOR', p('<code>/sifaris?id=1002</code> başqasının sifarişini göstərir və server sahibliyi yoxlamır.'),
        [Q('Bu zəifliyin qısaltması? (4 hərf)', 'idor', '', 8), Q('OWASP Top 10 (2021)-də Broken Access Control neçənci yerdədir?', '1', '', 8)]),
       ('SSRF', p('Server istifadəçinin verdiyi URL-ə özü sorğu göndərir.'),
        [Q('Serverin daxili ünvana sorğu göndərməsi zəifliyinin qısaltması?', 'ssrf', '', 10), Q('SSRF qorunması: URL ____ siyahısı (ingilis: allow...)', 'allowlist|allow list|allow|whitelist', 'İcazə siyahısı', 10)]),
      ]),
    ]


class Command(BaseCommand):
    help = 'Otaqları, tapşırıqları və sualları yaradır (istifadəçi cavabları qorunur)'

    def handle(self, *a, **k):
        for i, d in enumerate(data(), 1):
            room, _ = Room.objects.update_or_create(slug=d['slug'], defaults=dict(
                title=d['title'], icon=d['icon'], summary=d['summary'], difficulty=d['diff'], category=d['cat'],
                minutes=d['minutes'], is_premium=d['prem'], order=i))
            for n, (title, html, qs) in enumerate(d['tasks'], 1):
                task, _ = Task.objects.update_or_create(room=room, order=n, defaults=dict(title=title, content=html))
                for m, (text, ans, hint, pts) in enumerate(qs, 1):
                    Question.objects.update_or_create(task=task, order=m, defaults=dict(text=text, answer=ans, hint=hint, points=pts))
            self.stdout.write('room ' + d['slug'])
        self.stdout.write('ROOMS DONE')
