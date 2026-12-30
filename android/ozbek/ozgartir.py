"""HeliBoard v4.2 ni Özbek klaviaturaga aylantiradi: python3 ozgartir.py <heliboard> <words_uz.txt> <dicttool.jar> <java>"""
import re, sys, subprocess, pathlib
R, WORDS, JAR, JAVA = pathlib.Path(sys.argv[1]), *sys.argv[2:5]
M = R / 'app/src/main'
NOM = 'Özbek klaviatura'
rd = lambda p: p.read_text(encoding='utf-8')
wr = lambda p, s: p.write_text(s, encoding='utf-8', newline='\n')
def sub(p, *pairs):
    s = rd(p)
    for a, b in pairs:
        if a not in s: raise SystemExit(f'topilmadi: {p}: {a!r}')
        s = s.replace(a, b)
    wr(p, s)

# 1. Joylaşuv: kompyuterdagidek Ş va Ö uy qatorida; tutuq belgisi Ç ni bosib turganda
(M / 'assets/layouts/main/uzbek.json').unlink()
rows = ['q w e r t y u i o p ğ'.split(), 'a s d f g h j k l ş ö'.split(), 'z x c v b n m'.split() + ['ç ʼ']]
wr(M / 'assets/layouts/main/uzbek.txt', '\n\n'.join('\n'.join(r) for r in rows) + '\n')
wr(M / 'assets/locale_key_texts/uz.txt', '[popup_keys]\no ö\ng ğ\ns ş\nc ç\n\n[tlds]\nuz com.uz\n')

# 2. Birinçi işga tuşganda özbekça va rusça yoqiq turadi, keyin telefon tillari
sub(M / 'java/helium314/keyboard/latin/utils/SubtypeSettings.kt',
    ('val subtypes = systemLocales.mapNotNull { locale ->',
     'val wantedLocales = listOf("uz-UZ", "ru").map { Locale.forLanguageTag(it) } + systemLocales\n        val subtypes = wantedLocales.mapNotNull { locale ->'),
    ('            subtypesOfLocale?.firstOrNull()\n        }\n', '            subtypesOfLocale?.firstOrNull()\n        }.distinct()\n'))
sub(M / 'java/helium314/keyboard/latin/settings/Defaults.kt',
    ('PREF_SHOW_LANGUAGE_SWITCH_KEY = false', 'PREF_SHOW_LANGUAGE_SWITCH_KEY = true'),
    ('PREF_AUTO_CORRECTION = true', 'PREF_AUTO_CORRECTION = false'))

# 3. Nom, paket, belgi
sub(M / 'res/values/donottranslate.xml', ('translatable="false">HeliBoard<', f'translatable="false">{NOM}<'))
sub(M / 'res/values/strings.xml', ('HeliBoard Spell Checker', NOM + ' Spell Checker'), ('HeliBoard Settings', NOM + ' Settings'))
sub(M / 'res/values/clip_provider.xml', ('helium314.keyboard.', 'uz.ozbek.klaviatura.'))
sub(M / 'res/values/gesture_data.xml', ('>helium314.keyboard.provider<', '>uz.ozbek.klaviatura.provider<'))
V = '<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">\n  <path android:fillColor="%s" android:fillType="evenOdd" android:pathData="%s"/>\n</vector>\n'
dot = lambda x: f'M{x-4},36a4,4 0,1 0,8 0a4,4 0,1 0,-8 0z'
wr(M / 'res/drawable/ic_launcher_foreground.xml', V % ('#FFFFFF', 'M36,62a18,18 0,1 0,36 0a18,18 0,1 0,-36 0zM43,62a11,11 0,1 0,22 0a11,11 0,1 0,-22 0z' + dot(46) + dot(62)))
(M / 'res/drawable-v24/ic_launcher_background.xml').unlink()
wr(M / 'res/drawable/ic_launcher_background.xml', V % ('#0B6B57', 'M0,0h108v108h-108z'))
for d in ('mdpi', 'hdpi', 'xhdpi', 'xxhdpi', 'xxxhdpi'):
    for n in ('ic_launcher', 'ic_launcher_round'): (M / f'res/mipmap-{d}/{n}.png').unlink()
sub(R / 'app/build.gradle.kts',
    ('applicationId = "helium314.keyboard"', 'applicationId = "uz.ozbek.klaviatura"'), ('minSdk = 21', 'minSdk = 26'),
    ('versionCode = 4201', 'versionCode = 1'), ('versionName = "4.2"', 'versionName = "1.0"'),
    ('listOf("armeabi-v7a", "arm64-v8a", "x86", "x86_64")', 'listOf("armeabi-v7a", "arm64-v8a")'),
    ('"HeliBoard_$', '"Ozbek-klaviatura_$'),
    ('    buildTypes {\n        release {\n', '''    signingConfigs {
        create("ozbek") { // kalit git'dan taşqarida saqlanadi
            val f = file(System.getenv("OZBEK_KEYSTORE") ?: "yoq.jks")
            if (f.exists()) {
                storeFile = f
                storePassword = System.getenv("OZBEK_PASS")
                keyAlias = "ozbek"
                keyPassword = System.getenv("OZBEK_PASS")
            }
        }
    }

    buildTypes {
        release {
            if (System.getenv("OZBEK_KEYSTORE") != null) signingConfig = signingConfigs.getByName("ozbek")
'''))

# 4. Özbekça menyu matnlari yangi alifboda
def yangi(s):
    q = r"(?:\\'|[‘’ʻʼ'])"
    s = re.sub('([Oo])' + q, lambda m: 'Ö' if m[1] == 'O' else 'ö', s); s = re.sub('([Gg])' + q, lambda m: 'Ğ' if m[1] == 'G' else 'ğ', s)
    s = s.replace('AQSH', 'AQŞ')
    s = re.sub(r'\b(?:Hinglish|Launcher)', lambda m: m[0].replace('sh', '\1').replace('ch', '\2'), s)
    for a, b in (('Sh', 'Ş'), ('sh', 'ş'), ('Ch', 'Ç'), ('ch', 'ç')): s = s.replace(a, b)
    return re.sub(r'(?<=\w)[‘’](?=\w)', 'ʼ', s.replace('\1', 'sh').replace('\2', 'ch'))
p = M / 'res/values-uz/strings.xml'
wr(p, re.sub(r'(<(?:string|item)\b[^>]*>)([^<]*)', lambda m: m[1] + yangi(m[2]), rd(p)))

# 5. Luğat: alifbo loyihasining Vikipediya röyxati (CC BY-SA 4.0) + kundalik sözlar
SUHBAT = '''salom assalomu alaykum vaalaykum rahmat raxmat katta iltimos kerak kerakmas yöq ha mayli xöp böpti albatta balki zör yaxşi yaxşimisiz yaxşimisan
qalay qalaysiz qalaysan qandaysiz qandaysan qanday qaçon qayerda qayerga qayerdan nega nima nimaga kim kimga qança neçta neçi soat bugun ertaga keça hozir keyin
men sen siz biz ular meni seni sizni bizni menga senga sizga bizga mening sening sizning bizning mendan sizdan menda sizda özim özing özingiz
kel keling keldim keldi kelaman kelasan kelasiz kelyapman bor boraman borasan borasiz boryapman ketdim ketdik ketdi bordim bordi
qilaman qilasan qilasiz qilyapman qildim qildi qil qiling qilamiz böladi bölmaydi böldi bölsa bilaman bilmayman bilasizmi bilasanmi tuşundim tuşunarli
yozaman yozing yozdim yozib yubor yuboring yubordim yuboraman körişamiz köraman kördim köring aytdim ayting ayt telefon raqam manzil pul narxi
uy uyda uyga iş işda işga maktab dars oila ona onam ota otam opa opam aka akam uka ukam singil singlim öğlim qizim bolalar dost döst döstim döstlar
ovqat çoy non suv oş muborak tabriklayman tuğilgan kun bayram xayr sağ böling kutaman kutib tez sekin jinni zerikdim çarçadim uxlayman sevaman soğindim
şu bu u ana mana hamma hammasi heç heçqisi yoqasiz yana faqat juda köp oz biroz ham lekin çunki uçun bilan'''.split()
SUHBAT = [w for w in SUHBAT if w not in ('dost', 'yoqasiz')]
base = [l.strip() for l in open(WORDS, encoding='utf-8') if l.strip() and l[0] != '#']
QISQA = set('va bu öz ta şu da ni uç ön iş oq uy oy el et en ot er öq av öt yu un il aş oç us su ip iz ov ol uk ay ha u'.split())
keep = {}
for i, w in enumerate(base):
    if re.search('[wW]|sh|ch', w) and not w.startswith('Ishoq'): continue        # çet tilidagi sözlar
    if len(w) < 3 and w not in QISQA and not w.isupper(): continue
    keep[w] = max(20, 215 - int(17 * (i + 1) ** 0.22 * 1.05))
for w in SUHBAT: keep[w] = max(keep.get(w, 0), 175)
lines = ['dictionary=main:uz,locale=uz,description=Özbek (yangi alifbo),date=1798588800,version=1']
strip = {}
for w, f in sorted(keep.items(), key=lambda x: -x[1]):
    lines.append(f' word={w},f={f}')
    if 'ʼ' in w and w.replace('ʼ', '') not in keep: strip.setdefault(w.replace('ʼ', ''), w)
for a, w in strip.items(): lines += [f' word={a},f=1,not_a_word=true', f'  shortcut={w},f=14']   # mano -> maʼno
comb = R / 'main_uz.combined'; wr(comb, '\n'.join(lines) + '\n')
D = M / 'assets/dicts'
for f in D.glob('*.dict'):
    if f.name not in ('main_ru.dict', 'main_en-US.dict'): f.unlink()
subprocess.run([JAVA, '-jar', JAR, 'makedict', '-s', str(comb), '-d', str(D / 'main_uz.dict')], check=True)
print('sözlar', len(keep), 'tutuqli yordam', len(strip), 'dict', (D / 'main_uz.dict').stat().st_size)
wr(R / 'OZBEK.md', f'''# {NOM}

[HeliBoard](https://github.com/HeliBorg/HeliBoard) v4.2 asosida yasalgan, GPL-3.0 litsenziyasida. HeliBoard mualliflariga raşmat.

Asl loyihadan farqi: yangi özbek alifbosi joylaşuvi, özbekça luğat, nom va belgi, boşlanğiç tillar, menyu matnlari yangi alifboda.
Luğat [uktamov-sh/alifbo](https://github.com/uktamov-sh/alifbo) loyihasining röyxatidan olingan: özbekça Vikipediya mualliflari, CC BY-SA 4.0. Röyxat saralangan va kundalik sözlar bilan töldirilgan.
Bu mustaqil işlanma, davlatning rasmiy klaviaturasi emas.
'''.replace('raşmat', 'rahmat'))
