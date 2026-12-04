from django.core.management.base import BaseCommand
from courses.models import Lesson

MARK = '<!--deep-->'


def ex(a, b=None, c=None, d=None):
    h = MARK + '<hr class="deep"><h3>Ətraflı izah</h3><p>' + a + '</p>'
    if b:
        h += '<h3>Nümunə ilə</h3><p>' + b + '</p>'
    if c:
        h += '<div class="callout warn"><b>Tez-tez edilən səhv:</b> ' + c + '</div>'
    if d:
        h += '<div class="callout tip"><b>Yadda saxla:</b> ' + d + '</div>'
    return h


DEEP = {
 ('linux-esaslari', 1): ex(
  """Terminal (shell) yazdığın əmri oxuyur, proqramı işə salır və nəticəni göstərir. Qrafik pəncərələrdən fərqli olaraq əmrləri təkrar və avtomatlaşdıra bilərsən. Serverlərdə adətən qrafik interfeys olmur, ona görə terminal hər IT mütəxəssisi üçün vacibdir. Əmr belə qurulur: <code>əmr [parametrlər] [hədəf]</code>, məsələn <code>ls -l /etc</code>.""",
  """<code>pwd</code> yazanda <code>/home/aysel</code> çıxırsa, hazırda bu qovluqdasan. <code>cd Documents</code> yazsan ora girərsən, <code>pwd</code> yenə yazanda <code>/home/aysel/Documents</code> görərsən.""",
  """Böyük-kiçik hərfi qarışdırmaq: <code>Documents</code> və <code>documents</code> Linux-da fərqli adlardır.""",
  """Əmrdən əvvəl həmişə harada olduğunu <code>pwd</code> ilə yoxla."""),
 ('linux-esaslari', 2): ex(
  """<code>mkdir</code> qovluq, <code>touch</code> boş fayl yaradır. <code>cp</code> surət çıxarır, <code>mv</code> köçürür və ya adını dəyişir, <code>rm</code> silir. Linux-da zibil qutusu yoxdur: silinən fayl adətən geri qayıtmır.""",
  """<code>cp hesabat.txt ehtiyat.txt</code> iki fayl yaradır. <code>mv ehtiyat.txt arxiv/</code> onu arxiv qovluğuna köçürür və köhnə yerindən yox edir.""",
  """<code>rm -rf</code> ilə yanlış qovluğu silmək. Əvvəl <code>ls</code> ilə nəyi sildiyini gör.""",
  """Şübhən varsa <code>rm -i</code> işlət, o hər faylı silməzdən əvvəl soruşur."""),
 ('linux-esaslari', 3): ex(
  """Hər fayl üç qrupa icazə verir: sahib, qrup, digərləri. Hər qrup üçün r (oxu, 4), w (yaz, 2), x (icra, 1). Rəqəmləri toplayırsan: 7=rwx, 6=rw-, 5=r-x, 4=r--.""",
  """<code>chmod 640 sirr.txt</code>: sahib oxuyub yaza bilər (6), qrup yalnız oxuya bilər (4), digərləri heç nə edə bilməz (0).""",
  """Hər şeyə <code>chmod 777</code> vermək. Bu, hər kəsə yazmaq icazəsi verir və təhlükəlidir.""",
  """Minimum icazə prinsipi: yalnız lazım olanı ver."""),
 ('sebeke-esaslari', 1): ex(
  """IP ünvan şəbəkədə cihazın ünvanıdır, DNS isə insan oxuyan adı (google.com) IP-yə çevirir. Brauzer əvvəl DNS-dən ünvan soruşur, sonra həmin IP-yə qoşulur. Ev şəbəkəsində ünvanlar çox vaxt 192.168.x.x kimi özəl (private) olur, internetdə isə ictimai (public) IP işlədilir.""",
  """<code>nslookup example.com</code> DNS serverindən ünvan istəyir. Cavabda sayt adının arxasındakı IP görünür.""",
  """DNS və IP-ni eyni şey zənn etmək. DNS yalnız ad-ünvan çevirməsidir.""",
  """DNS adların telefon kitabçasıdır."""),
 ('sebeke-esaslari', 2): ex(
  """IP binanın ünvanı, port isə mənzil nömrəsidir. Eyni serverdə bir neçə xidmət müxtəlif portlarda işləyir: 22 (SSH), 80 (HTTP), 443 (HTTPS). Protokol isə danışıq qaydasıdır, məsələn HTTP veb üçün.""",
  """<code>https://sayt.az</code> yazanda brauzer avtomatik 443 portuna qoşulur.""",
  """Lazımsız açıq portları qoymaq. Hər açıq port potensial hücum nöqtəsidir.""",
  """Yalnız lazım olan portları aç."""),
 ('sebeke-esaslari', 3): ex(
  """<code>ping</code> paket göndərib cavab gözləyir və gecikməni ms ilə göstərir. <code>traceroute</code> (Windows-da <code>tracert</code>) paketin hansı düyünlərdən keçdiyini göstərir və problemin harada olduğunu tapmağa kömək edir.""",
  """<code>ping 8.8.8.8</code> cavab verirsə internet var. <code>ping google.com</code> işləmirsə, problem DNS-dədir.""",
  """Ping cavab vermir deyə cihazın söndüyünü düşünmək. Bəzi serverlər ping-i bloklayır.""",
  """Əvvəl IP ilə ping et, sonra ad ilə: beləcə DNS problemini ayırd edirsən."""),
 ('sql-baslangic', 1): ex(
  """SELECT cədvəldən məlumat oxuyur. <code>SELECT ad, soyad</code> yalnız lazım olan sütunları seçir, <code>*</code> isə hamısını. Verilənlər bazası məlumatı cədvəllərdə sətir və sütunlarla saxlayır.""",
  """<code>SELECT ad FROM istifadeciler;</code> bütün istifadəçi adlarını qaytarır.""",
  """Hər yerdə <code>SELECT *</code> yazmaq. Böyük cədvəldə yavaşdır və lazımsız məlumat çəkir.""",
  """Yalnız lazım olan sütunları seç."""),
 ('sql-baslangic', 2): ex(
  """<code>WHERE</code> şərtə uyğun sətirləri süzür, <code>ORDER BY</code> sıralayır, <code>LIMIT</code> sətir sayını məhdudlaşdırır. Şərtləri <code>AND</code>, <code>OR</code> ilə birləşdirə bilərsən.""",
  """<code>SELECT ad FROM istifadeciler WHERE yas &gt;= 18 ORDER BY ad;</code> yetkin istifadəçiləri əlifba ilə verir.""",
  """<code>WHERE</code> yazmadan <code>DELETE</code> və ya <code>UPDATE</code> işlətmək: bütün sətirləri dəyişir.""",
  """Dəyişiklikdən əvvəl eyni <code>WHERE</code> ilə <code>SELECT</code> edib nəticəyə bax."""),
 ('sql-baslangic', 3): ex(
  """Məlumat adətən bir neçə cədvələ bölünür (istifadəçilər, sifarişlər). JOIN onları ortaq açarla (məs. istifadeci_id) birləşdirir. <code>INNER JOIN</code> yalnız hər iki tərəfdə uyğunluğu olanları qaytarır.""",
  """Sifariş cədvəlində istifadeci_id var. JOIN ilə hər sifarişin yanında sahibinin adını görürsən.""",
  """Birləşdirmə şərtini (<code>ON</code>) unutmaq: nəticə kütləvi və mənasız olur.""",
  """JOIN ortaq sütun üzrə cədvəlləri yanaşı qoymaqdır."""),
 ('kiber-esaslar', 1): ex(
  """Məxfilik məlumatı icazəsiz görməkdən, bütövlük icazəsiz dəyişməkdən, əlçatanlıq isə xidmətin lazım olanda işləməsindən qoruyur. Hər hücum bunlardan birinə vurur: məlumat oğurluğu məxfiliyə, saxta dəyişiklik bütövlüyə, DDoS əlçatanlığa.""",
  """Fidyə proqramı (ransomware) faylları şifrələyib əlçatanlığı pozur.""",
  """Yalnız məxfiliyə fikir verib əlçatanlığı unutmaq.""",
  """Hər qərardan əvvəl soruş: bu, C, I, A-dan hansına təsir edir?"""),
 ('kiber-esaslar', 2): ex(
  """Parolun gücü uzunluqdan asılıdır. Uzun cümlə parolu (məs. 4-5 təsadüfi söz) qısa mürəkkəb paroldan yaxşıdır. 2FA ikinci doğrulama mərhələsidir: parol sızsa belə hesabı qoruyur.""",
  """at-kitab-mavi-sirr-47 kimi parol təxmin etmək çox çətindir və yadda saxlamaq asandır.""",
  """Eyni parolu bir neçə saytda işlətmək: biri sızsa, hamısı təhlükədə olur.""",
  """Parol meneceri və 2FA birlikdə ən yaxşı müdafiədir."""),
 ('kiber-esaslar', 3): ex(
  """Fişinq sənin etibarından istifadə edir: bankdan, kuryer şirkətindən və ya tanış şəxsdən gəlmiş kimi mesaj göndərir. Məqsəd parolu, kart məlumatını və ya zərərli faylı almaqdır. Təcili və qorxudan mesajlara xüsusi diqqət et.""",
  """Hesabın 1 saata bağlanacaq mesajındakı link bank0f.com kimi bir hərf fərqli ünvana aparır.""",
  """Linkə tez klikləmək. Əvvəl üzərinə apar və real ünvanı gör.""",
  """Şübhə varsa linki açma, saytı özün brauzerə yaz."""),
 ('python-baslangic', 1): ex(
  """Dəyişən dəyəri saxlayan addır. Python tipi özü müəyyən edir: str (mətn), int (tam ədəd), float (kəsr), bool (True/False). f-string ilə mətnin içinə dəyər qoyulur.""",
  """<code>yas = 25</code> yazandan sonra <code>yas + 1</code> 26 verir. Amma <code>'25' + '1'</code> mətn birləşməsidir və '251' verir.""",
  """Mətn ilə ədədi qarışdırmaq: <code>'yaş: ' + 25</code> xəta verir.""",
  """Tipi <code>type(dəyişən)</code> ilə yoxlaya bilərsən."""),
 ('python-baslangic', 2): ex(
  """<code>if/else</code> proqrama qərar verdirir, <code>for</code> təkrar edir. Python-da blok boşluqla (4 boşluq) göstərilir, bu çox vacibdir. <code>range(5)</code> 0,1,2,3,4 verir (5 daxil deyil).""",
  """<code>for i in range(3): print(i)</code> 0, 1, 2 çap edir.""",
  """Girintini (boşluğu) səhv yazmaq: IndentationError xətası verir.""",
  """Sıfırdan saymaq: ilk element 0-dır."""),
 ('python-baslangic', 3): ex(
  """Funksiya təkrar yazılan kodu bir ada yığır. Parametr qəbul edir, <code>return</code> ilə nəticə qaytarır. Bu, kodu qısa və oxunaqlı edir və testi asanlaşdırır.""",
  """<code>def kvadrat(x): return x * x</code> yazandan sonra <code>kvadrat(5)</code> 25 verir.""",
  """<code>return</code> əvəzinə <code>print</code> yazmaq: funksiya dəyər qaytarmır, yalnız göstərir.""",
  """Bir funksiya bir iş görsün."""),
 ('python-baslangic', 4): ex(
  """Siyahı (list) sıralı dəyərlər toplusudur, lüğət (dict) açar-dəyər cütləridir. Siyahıda indeks (0-dan), lüğətdə açar ilə çıxış edirsən.""",
  """<code>m = ['alma', 'nar']</code> olsa, <code>m[0]</code> 'alma' verir. <code>s = {'ad': 'Leyla'}</code> olsa, <code>s['ad']</code> 'Leyla' verir.""",
  """Siyahıda olmayan indeksi çağırmaq (IndexError).""",
  """<code>len(siyahı)</code> elementlərin sayını verir."""),
 ('python-baslangic', 5): ex(
  """Tapşırıqda dövr və toplama birlikdə işləyir: <code>cem</code> dəyişəni 0-dan başlayır, hər addımda <code>i</code> ona əlavə olunur. Sonda <code>cem</code> 55 olmalıdır (1+2+...+10).""",
  """<code>cem += i</code> yazılışı <code>cem = cem + i</code> ilə eynidir.""",
  """<code>cem</code>-i dövrün içində sıfırlamaq: hər dəfə yenidən 0 olur.""",
  """Nəticəni <code>print</code> ilə yoxla."""),
 ('web-xss', 1): ex(
  """XSS-in əsası belədir: brauzer səhifədə gələn hər JavaScript-ə eyni etibarla baxır. Onu saytın özü yazıb, yoxsa istifadəçi yeridib, fərqi bilmir. Ona görə istifadəçi məlumatı səhifəyə yazılanda kod kimi yox, mətn kimi göstərilməlidir.""",
  """Axtarış qutusuna yazılan mətn nəticə səhifəsində olduğu kimi göstərilirsə, mətnin içindəki skript etiketi işləyə bilər.""",
  """Zəifliyi yalnız skript etiketi ilə eyniləşdirmək. Başqa üsullar da var, ona görə düzgün həll escape-dir.""",
  """Qayda: məlumat mətndir, heç vaxt kod deyil."""),
 ('web-xss', 2): ex(
  """Reflected XSS-də zərərli məlumat sorğuda gəlir və dərhal cavaba qarışır. Hücumçu hazırlanmış linki qurbana göndərir, qurban klikləyəndə kod onun brauzerində işləyir.""",
  """<code>/axtar?q=...</code> ünvanında q parametri səhifədə təmizlənmədən göstərilirsə, link zərərli məzmun daşıya bilər.""",
  """Bu linki yalnız mən açıram deyə düşünmək: link başqasına göndərilə bilər.""",
  """Axtarış, xəta və yönləndirmə səhifələrini xüsusilə yoxla."""),
 ('web-xss', 3): ex(
  """Stored XSS-də məlumat bazada saxlanır və hər ziyarətçiyə göstərilir. Ən təhlükəlisidir, çünki qurban linkə klikləməyə ehtiyac duymur, yalnız səhifəni açır.""",
  """Şərh formasında yazılan zərərli məzmun bazaya düşür və şərhlərə baxan hər kəsin brauzerində işləyir.""",
  """Şərhi göstərəndə <code>|safe</code> işlətmək: Django-nun avtomatik müdafiəsini söndürür.""",
  """İstifadəçi məzmununu heç vaxt <code>|safe</code> ilə göstərmə."""),
 ('web-xss', 4): ex(
  """DOM XSS-də server təmiz cavab verir, amma səhifədəki JavaScript URL hissəsini (məs. #hash) oxuyub <code>innerHTML</code> ilə səhifəyə yazır. Problem serverdə yox, brauzer kodundadır, ona görə server tərəfi escape kömək etmir.""",
  """<code>innerHTML = location.hash</code> əvəzinə <code>textContent = location.hash</code> yazanda məlumat mətn kimi göstərilir.""",
  """Yalnız server kodunu yoxlayıb JavaScript-i unutmaq.""",
  """<code>innerHTML</code>, <code>document.write</code>, <code>eval</code> şübhəli işarələrdir."""),
 ('web-xss', 5): ex(
  """Müdafiə qatlıdır: (1) çıxışı escape et, (2) cookie-yə HttpOnly qoy, (3) CSP ilə icazəsiz skripti blokla, (4) girişi yoxla. Bir qat səhv olsa, digərləri qoruyur.""",
  """HttpOnly olan sessiya cookie-sini JavaScript oxuya bilmir, ona görə XSS olsa belə sessiya oğurlanmır.""",
  """Yalnız girişi süzgəcdən keçirib escape etməməyi kifayət saymaq.""",
  """Müdafiə dərinliyi: bir neçə qat birlikdə."""),
 ('web-csrf', 1): ex(
  """CSRF brauzerin cookie-ni avtomatik göndərməsindən istifadə edir. Sən bankda daxil olmusan, zərərli səhifə gizli forma ilə bank ünvanına sorğu göndərir, brauzer sənin cookie-ni əlavə edir və bank sorğunu sənin etdiyin kimi qəbul edir.""",
  """Başqa saytdakı gizli forma bank ünvanına POST göndərir, sən heç nə görmürsən.""",
  """CSRF ilə XSS-i qarışdırmaq. XSS saytda kod icra edir, CSRF isə mövcud girişdən sui-istifadə edir.""",
  """Əsas anlayış: brauzer sorğunun mənşəyindən asılı olmayaraq cookie göndərir."""),
 ('web-csrf', 2): ex(
  """Vəziyyəti dəyişən əməliyyat yalnız cookie ilə təsdiqlənirsə, hücumçu eyni sorğunu hazırlaya bilər. GET ilə silmə və ya dəyişmə daha da təhlükəlidir, çünki şəkil etiketi ilə belə tətiklənə bilər.""",
  """<code>/hesab/sil?id=5</code> GET linkidir. Başqa sayt onu şəkil kimi yükləyib hesabı sildirə bilər.""",
  """Silmə və dəyişikliyi GET ilə etmək.""",
  """GET yalnız oxumaq üçündür."""),
 ('web-csrf', 3): ex(
  """CSRF token hər forma üçün təsadüfi dəyərdir və sessiya ilə bağlıdır. Hücumçu onu bilmədiyindən sorğunu qura bilmir. SameSite cookie əlavə qatdır: başqa saytdan gələn sorğularda cookie göndərilmir.""",
  """Django-da csrf_token şablon etiketi formaya gizli sahə əlavə edir. Yoxdursa server 403 qaytarır.""",
  """<code>@csrf_exempt</code> ilə qorunmanı söndürmək.""",
  """Hər POST formasında token olmalıdır."""),
 ('web-sqli', 1): ex(
  """SQL injection istifadəçi məlumatının SQL kodunun bir hissəsinə çevrilməsidir. Sətirləri birləşdirib sorğu yaradanda verilən məlumat sorğunun strukturunu dəyişə bilər.""",
  """Giriş formasında istifadəçi adına <code>admin' --</code> yazılsa, <code>--</code> ondan sonrakı hissəni şərhə çevirir və parol yoxlaması sorğudan düşə bilər.""",
  """Tək dırnağı süzgəcdən keçirməyi həll saymaq. Düzgün həll parametrli sorğudur.""",
  """Məlumat və kod ayrı olmalıdır."""),
 ('web-sqli', 2): ex(
  """In-band növündə nəticə cavabda görünür. Blind növündə nəticə görünmür, hücumçu cavabın dəyişməsindən (doğru/yalan, gecikmə) nəticə çıxarır. Növü bilmək aşkar etməyə kömək edir.""",
  """Səhifə bir halda tapıldı, digər halda tapılmadı yazırsa, bu fərq blind üsulu üçün siqnaldır.""",
  """Xəta mesajı görünmürsə zəiflik yoxdur deyə düşünmək.""",
  """Xəta mesajlarını istifadəçidən gizlət."""),
 ('web-sqli', 3): ex(
  """UNION iki sorğunun nəticəsini birləşdirir, bunun üçün sütun sayı və tipləri uyğun olmalıdır. Sütun sayı ORDER BY ilə tapılır: xəta verməyən ən böyük rəqəm sütun sayıdır.""",
  """<code>ORDER BY 3</code> işləyir, <code>ORDER BY 4</code> xəta verirsə, sorğu 3 sütun qaytarır.""",
  """Bu biliklərdən icazəsiz sistemdə istifadə etmək qanunsuzdur.""",
  """Yalnız öz laboratoriyanda və ya icazə ilə tətbiq et."""),
 ('web-sqli', 4): ex(
  """Parametrli sorğuda SQL şablonu və məlumat ayrı göndərilir. Verilənlər bazası məlumatı heç vaxt kod kimi icra etmir. ORM (Django) bunu avtomatik edir.""",
  """<code>cursor.execute('SELECT * FROM users WHERE ad = %s', [ad])</code> təhlükəsizdir, f-string ilə birləşdirmək isə yox.""",
  """Parametrli sorğunun içində yenə f-string işlətmək.""",
  """Həmişə <code>%s</code> və ya <code>?</code> yer tutucusu işlət."""),
}


class Command(BaseCommand):
    help = 'Əsas dərslərə ətraflı izah, nümunə, səhv və xülasə blokları əlavə edir'

    def handle(self, *a, **k):
        n = 0
        for (slug, order), extra in DEEP.items():
            for l in Lesson.objects.filter(course__slug=slug, order=order):
                if MARK not in l.content:
                    l.content += extra
                    l.save()
                    n += 1
        self.stdout.write(f'DEEP DONE: {n} dərs genişləndirildi')
        