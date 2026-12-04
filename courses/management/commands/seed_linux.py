from django.core.management.base import BaseCommand
from courses.models import Course, Lesson, Challenge
from sections.models import Section
from courses.management.commands.seed_all import p, ul, code


def shot(n, cap):
    return (f'<figure class="shot"><img src="/static/img/linux/p{n}.jpg" alt="{cap}" loading="lazy">'
            f'<figcaption>{cap}</figcaption></figure>')


def table(rows):
    body = ''.join(f'<tr><td><code>{a}</code></td><td>{b}</td></tr>' for a, b in rows)
    return f'<table class="board"><tr><th>Əmr</th><th>Nə edir</th></tr>{body}</table>'


LESSONS = [
 ('Haradayam? pwd və cd', True,
  p('Terminalda ən vacib vərdiş: <b>harada olduğunu bilmək</b>. Bütün əmrlər hazırkı qovluğa görə işləyir.') +
  code('pwd                  # hazırkı qovluğu göstər (Print Working Directory)\n/root/Desktop\n\ncd qovluq            # qovluğa daxil ol (Change Directory)\ncd ..                # bir qovluq geriyə çıx\ncd ../qovluq2        # bir geriyə çıx və qonşu qovluğa gir') +
  ul('<code>.</code> hazırkı qovluq, <code>..</code> bir yuxarı (ana) qovluqdur', '<code>cd ~</code> ev qovluğuna, <code>cd -</code> əvvəlki qovluğa qaytarır', 'Linux <b>böyük-kiçik hərfə həssasdır</b>: <code>Qovluq</code> və <code>qovluq</code> fərqli adlardır') +
  shot(4, '<code>cd ..</code> və <code>cd ../qovluq2</code> əmrləri ilə qovluqlar arasında keçid') +
  p('<b>Təhlükəsizlik qaydası:</b> təlim zamanı Kali-ni virtual maşında və ya test qovluğunda işlət. Silmə əmrlərindən əvvəl həmişə <code>pwd</code> ilə yerini yoxla.')),
 ('Yaratmaq və siyahılamaq: mkdir, touch, ls', False,
  p('Qovluq və fayl yaratmaq, sonra onların siyahısına baxmaq:') +
  code('mkdir qovluq                          # qovluq yarat (Make Directory)\ntouch file.txt                        # boş fayl yarat (var olanın vaxt möhürünü yeniləyir)\ntouch file1.txt file2.txt file3.txt   # bir neçə fayl birdən\n\nls                                    # fayl və qovluqların siyahısı\nls -a                                 # gizli fayllar da (adı nöqtə ilə başlayanlar)\nls -l                                 # ətraflı məlumatla') +
  shot(1, 'pwd, mkdir, cd, touch, ls, ls -a və ls -l əmrlərinin nəticəsi') +
  p('<b><code>ls -l</code> çıxışını oxumaq:</b>') +
  code('-rw-r--r-- 1 root root    0 Jan 20 07:34 file1.txt\ndrwxr-xr-x 2 root root 4096 Jan 20 07:35 qovluq1') +
  ul('<b>1-ci simvol:</b> <code>-</code> fayl, <code>d</code> qovluq', 'Sonrakı 9 simvol: icazələr (sahib / qrup / digərləri), hər biri üçün r=oxu, w=yaz, x=icra', 'Sonra: bağlantı sayı, sahib, qrup, ölçü (bayt), tarix, ad') +
  p('<code>ls -a</code> çıxışında <code>.</code> və <code>..</code> həmişə görünür, bunlar hazırkı və ana qovluqdur.')),
 ('Silmək: rmdir, rm və wildcard-lar', False,
  p('Linux-da <b>zibil qutusu yoxdur</b>: silinən fayl geri qayıtmır. Ona görə bu dərsi diqqətlə oxu.') +
  code('rmdir qovluq1        # yalnız BOŞ qovluğu silir\nrm file1.txt         # faylı silir\nrm -r qovluq         # qovluğu içindəkilərlə silir (-r = rekursiv)\nrm -i file.txt       # silməzdən əvvəl təsdiq soruşur') +
  shot(2, 'rmdir, rm, rm *.txt və rm file* əmrləri') +
  p('<b>Wildcard (şablon) simvolları</b> bir neçə faylı bir əmrlə seçməyə imkan verir:') +
  table([('*', 'istənilən sayda simvol (sıfır da ola bilər)'), ('?', 'tam olaraq <b>1</b> simvol')]) +
  code('rm *.txt         # uzantısı .txt olan bütün fayllar\nrm file*         # adı "file" ilə başlayan bütün fayllar\nrm file?.txt     # file1.txt, file2.txt, filea.txt... (? yerində 1 simvol)\n                 # file10.txt silinmir, çünki 10 iki simvoldur') +
  shot(3, 'rm file?.txt və təhlükəli rm -rf * əmri') +
  p('<b>Diqqət:</b> <code>rm -rf *</code> qovluqdakı <u>hər şeyi</u> təsdiqsiz silir. Səhv qovluqda işlətsən, vacib fayllar itə bilər. Əmrdən əvvəl <code>pwd</code> və <code>ls</code> ilə yoxla.')),
 ('Kopyalamaq və köçürmək: cp, mv', False,
  p('<code>cp</code> faylın <b>surətini</b> çıxarır (orijinal qalır), <code>mv</code> isə faylı <b>köçürür</b> (orijinal yox olur).') +
  code('cp file4.txt ../qovluq2/     # kopyala: file4.txt hər iki qovluqda var\nmv file3.txt ../qovluq2       # köçür: file3.txt yalnız qovluq2-dədir\ncp -r qovluq yeni_qovluq     # qovluğu kopyalamaq üçün -r lazımdır\nmv kohne.txt yeni.txt         # eyni əmr adı dəyişmək üçün də işlənir') +
  shot(7, 'cp ilə fayl qovluq2-yə kopyalanır, hər iki qovluqda görünür') +
  shot(8, 'mv ilə fayl köçürülür, mənbə qovluqdan yox olur') +
  p('<b>Yadda saxla:</b> <code>cp</code> = surət, <code>mv</code> = köçürmə və ya yenidən adlandırma.')),
 ('Faylı oxumaq: cat, less, more', False,
  p('Fayl məzmununa baxmağın bir neçə yolu var:') +
  code('cat file.txt        # bütün məzmunu birdən çap edir\ncat < file.txt      # eyni nəticə (faylı əmrin girişinə yönləndirir)\nless file.txt       # səhifə-səhifə oxu; q = çıx, boşluq = növbəti səhifə\nmore file.txt       # köhnə, sadə variant') +
  shot(9, 'cat, cat &lt; file, less və more ilə faylın oxunması') +
  ul('Kiçik fayl üçün <code>cat</code>, uzun fayl üçün <code>less</code> daha rahatdır', 'Faylın əvvəlinə/sonuna baxmaq üçün: <code>head -n 5 file.txt</code> və <code>tail -n 5 file.txt</code>', 'Terminalda <code>#</code> işarəsindən sonrakı mətn şərhdir, icra olunmur')),
 ('Axtarış: grep, find, locate, which', False,
  p('Böyük sistemdə lazım olan faylı və ya mətni tapmaq üçün əsas alətlər:') +
  code('cat file.txt | grep "Lorem"       # | (pipe) əmrin çıxışını növbəti əmrə ötürür\ngrep -i "lorem" file.txt             # -i böyük-kiçik hərfi ayırma\ngrep -R normal .                     # -R: cari qovluqda və alt qovluqlarda axtar\n\nfind / -type f -name "file*" -exec ls -l {} \\;\nwhich python                         # əmrin yolunu göstər: /usr/bin/python\nlocate passwd                        # fayl yerini sürətli tap') +
  shot(10, 'grep ilə mətn axtarışı və find ilə fayl axtarışı') +
  shot(6, 'which və locate əmrləri') +
  p('<b><code>find</code> əmrini hissə-hissə oxu:</b>') +
  table([('/', 'axtarışa kök qovluqdan başla'), ('-type f', 'yalnız fayllar (d = qovluq)'), ('-name "file*"', 'adı file ilə başlayanlar'), ('-exec ls -l {} \\;', 'tapılan hər nəticə üçün ls -l işlət')]) +
  p('<b>find və locate fərqi:</b> <code>find</code> real vaxtda diski gəzir (yavaş, dəqiq), <code>locate</code> hazır bazadan axtarır (sürətli, amma təzə faylları görməyə bilər, <code>updatedb</code> lazım ola bilər).')),
 ('Kömək almaq: man və paket quraşdırma', False,
  p('Əmrin nə etdiyini xatırlamırsan? Sistemin öz təlimatı var:') +
  code('man ls              # ls əmrinin təlimatı (q = çıx, / = axtar, boşluq = növbəti səhifə)\nls --help           # qısa kömək\n\napt-get install man-db   # man işləmirsə quraşdır (Kali/Debian, root tələb edir)') +
  shot(5, 'man-db paketinin apt-get ilə quraşdırılması') +
  p('<b>Peşəkar vərdiş:</b> yeni əmrlə qarşılaşanda əvvəl <code>man</code> və ya <code>--help</code> ilə oxu, sonra sına.')),
 ('Xülasə cədvəli və laboratoriya', False,
  p('Kursda öyrəndiyin əmrlər bir yerdə:') +
  table([('pwd', 'hazırkı qovluğu göstər'), ('cd, cd .., cd ~', 'qovluğa keç / geri / ev qovluğuna'), ('ls, ls -a, ls -l', 'siyahı / gizlilərlə / ətraflı'),
         ('mkdir, touch', 'qovluq / fayl yarat'), ('rmdir, rm, rm -r', 'boş qovluğu / faylı / qovluğu sil'), ('cp, mv', 'kopyala / köçür və ya adı dəyiş'),
         ('cat, less, more', 'faylı oxu'), ('grep, find, locate, which', 'mətn və fayl axtarışı'), ('man, --help', 'kömək al')]) +
  p('İndi biliklərini sına! Laboratoriyadakı Linux tapşırıqlarını həll et, flag tap və xal qazan:') +
  '<p><a class="btn" href="/labs/?cat=linux">Linux laboratoriyasına keç →</a></p>'),
]


def labs():
    f = lambda t: f'CYBERIT{{{t}}}'
    L = []
    L.append(('linux-harada', 'Haradayam?', 'easy', 10, False,
              p('Terminalda belə nəticə çıxdı:') + code('/root/Desktop') + p('Bu nəticəni hansı əmr verir? Cavabı flag formatında yaz: <code>CYBERIT{emr}</code>'),
              'Print Working Directory.', f('pwd')))
    L.append(('linux-gizli-fayl', 'Gizli fayl', 'easy', 15, False,
              p('İki əmrin nəticəsinə bax:') + code('$ ls\nnotlar.txt  proqram.py\n\n$ ls -a\n.  ..  .sirr_fayl  notlar.txt  proqram.py') +
              p('Gizli faylın adı nədir? Flag-də <b>əvvəlindəki nöqtəsiz</b> yaz: <code>CYBERIT{ad}</code>'),
              'Adı nöqtə ilə başlayan fayllar gizlidir. . və .. qovluqdur.', f('sirr_fayl')))
    L.append(('linux-qovluq-tap', 'Qovluğu tap', 'easy', 15, False,
              p('<code>ls -l</code> çıxışı:') + code('-rw-r--r-- 1 root root  574 Jan 20 08:25 hesabat.txt\ndrwxr-xr-x 2 root root 4096 Jan 20 08:35 arxiv\n-rwxr-xr-x 1 root root 1280 Jan 20 08:40 skan.sh\n-rw------- 1 root root   88 Jan 20 08:41 parollar.txt') +
              p('Hansı sətir <b>qovluqdur</b>? Flag: <code>CYBERIT{ad}</code>'), 'Sətrin ilk simvoluna bax: d = directory.', f('arxiv')))
    L.append(('linux-gizli-icaze', 'Yalnız sahibə', 'medium', 20, False,
              p('Yuxarıdakı kimi bir qovluqda bu fayllar var:') + code('-rw-r--r-- 1 root root  574 hesabat.txt\n-rwxr-xr-x 1 root root 1280 skan.sh\n-rw------- 1 root root   88 parollar.txt\n-rw-rw-r-- 1 root root  300 qeyd.txt') +
              p('Yalnız <b>sahibinin</b> icazəsi olan (qrup və digərləri heç nə edə bilməyən) fayl hansıdır? Flag: <code>CYBERIT{ad}</code> (uzantısı ilə, məs. ad.txt)'),
              'Sonuncu 6 simvolun hamısı tire (-) olmalıdır.', f('parollar.txt')))
    L.append(('linux-rm-r', 'Qovluğu silmək', 'easy', 10, False,
              p('<code>rm qovluq</code> yazanda qovluq silinmir. Qovluğu içindəkilərlə birlikdə silmək üçün <code>rm</code>-ə hansı <b>kiçik hərf</b> parametri əlavə olunur? Flag: <code>CYBERIT{herf}</code>'),
              'Rekursiv sözünün ilk hərfi.', f('r')))
    L.append(('linux-sual-isaresi', 'Sual işarəsi (?)', 'medium', 20, False,
              p('Qovluqda bu fayllar var:') + code('file1.txt  file2.txt  file3.txt  file4.txt  file10.txt  filea.txt  notes.txt  file.txt') +
              p('<code>rm file?.txt</code> əmri <b>neçə fayl</b> silər? Flag: <code>CYBERIT{say}</code>'), '? tam olaraq 1 simvol deməkdir (nə 0, nə 2).', f('5')))
    L.append(('linux-ulduz', 'Ulduz (*)', 'medium', 20, False,
              p('Qovluqda bu fayllar var:') + code('file1.txt  file2.txt  myfile.txt  file.txt  Readme.md  files.zip') +
              p('<code>rm file*</code> əmrindən sonra <b>neçə fayl qalır</b>? Flag: <code>CYBERIT{say}</code>'), 'file* adı "file" ilə BAŞLAYAN faylları seçir. myfile.txt "my" ilə başlayır.', f('2')))
    L.append(('linux-cp-mv', 'Kopyala və köçür', 'medium', 25, False,
              p('<code>qovluq1</code>-də 3 fayl var: <code>a.txt b.txt c.txt</code>. <code>qovluq2</code> boşdur. Bu əmrlər ardıcıl işlədilir:') +
              code('cd qovluq1\ncp a.txt ../qovluq2/\nmv b.txt ../qovluq2/\nrm c.txt') +
              p('Sonda qovluq1-də və qovluq2-də neçə fayl var? Flag formatı: <code>CYBERIT{x-y}</code> (x = qovluq1, y = qovluq2)'), 'cp orijinalı saxlayır, mv aparır, rm yox edir.', f('1-2')))
    L.append(('linux-grep-say', 'grep sayğacı', 'medium', 25, False,
              p('<code>log.txt</code> faylı:') + code('INFO  server basladi\nERROR disk dolu\nINFO  istifadeci girdi\nERROR baglanti kesildi\nerror kicik herfle yazilib\nWARN  yaddas az\nERROR parol sehv\nINFO  cixis') +
              p('<code>cat log.txt | grep "ERROR"</code> neçə sətir göstərər? Flag: <code>CYBERIT{say}</code>'), 'grep böyük-kiçik hərfi ayırır (-i olmadan).', f('3')))
    L.append(('linux-icazeler-2', 'İcazə labirinti', 'hard', 60, True,
              p('İstifadəçi <b>aysel</b>, qrupları: <code>aysel</code> və <code>devs</code>. Fayllar:') +
              code('-rw-r--r-- 1 orxan devs   rep.txt\n-rw-rw---- 1 orxan devs   plan.txt\n-rwx------ 1 aysel aysel  skript.sh\n-r--rw-rw- 1 aysel devs   kilid.txt\n-rw-r--rw- 1 orxan orxan  acik.txt') +
              p('Aysel <b>neçə fayla yaza bilər</b>? Flag: <code>CYBERIT{say}</code>'),
              'Linux əvvəl istifadəçinin sahib, qrup, yoxsa digər olduğunu təyin edir və yalnız həmin qrupun icazəsinə baxır.', f('3')))
    return L


class Command(BaseCommand):
    help = 'Linux əmrləri kursunu və Linux laboratoriya tapşırıqlarını yaradır'

    def handle(self, *a, **k):
        course, _ = Course.objects.update_or_create(slug='linux-emrleri', defaults=dict(
            title='Linux əmrləri (Kali)', icon='🐧', level='beginner', is_premium=False,
            description='Terminalda naviqasiya, fayl əməliyyatları, silmə, kopyalama, oxuma və axtarış: real Kali Linux ekran görüntüləri ilə.'))
        for n, (title, free, html) in enumerate(LESSONS, 1):
            Lesson.objects.update_or_create(course=course, order=n, defaults=dict(title=title, content=html, is_free_preview=free))
        sec = Section.objects.filter(slug='linux').first()
        if sec:
            sec.courses.add(course)
        self.stdout.write('course linux-emrleri')
        for slug, title, diff, pts, prem, desc, hint, flag in labs():
            Challenge.objects.update_or_create(slug=slug, defaults=dict(
                title=title, category='linux', difficulty=diff, points=pts, is_premium=prem, description=desc, hint=hint, flag=flag))
            self.stdout.write('lab ' + slug)
        self.stdout.write('LINUX DONE')
