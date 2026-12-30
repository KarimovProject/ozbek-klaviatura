# Özbek klaviatura

Yangi özbek alifbosi uçun bepul va oçiq kodli klaviatura: **Android, Windows, Linux va macOS**.
Ö, Ğ, Ş, Ç harflarining har biriga alohida tugma ajratilgan.

<img src="rasmlar/android.png" width="380" alt="Android klaviaturasining körinişi">

## Yuklab oliş

Tayyor fayllar: **[Releases](https://github.com/KarimovProject/ozbek-klaviatura/releases/latest)**

| Tizim | Qanday örnatiladi |
|---|---|
| Android 8+ | APK faylni oçing, keyin ilovadagi qadamlarni bajaring |
| Windows 10/11 (x64) | Arxivni oçib, `Ornatish.cmd` ni işga tuşiring |
| Linux | Arxivni oçib, `sudo sh ornatish.sh` buyruğini bering |
| macOS | Arxivdagi `OQING.txt` böyiça faylni nusxalang |

## Kompyuterdagi tugmalar

| Tugma | Oddiy | Shift | AltGr (Mac: Option) | AltGr + Shift |
|---|---|---|---|---|
| `;` | ş | Ş | ; | : |
| `'` | ö | Ö | ' | " |
| `[` | ç | Ç | [ | { |
| `]` | ğ | Ğ | ] | } |
| `` ` `` | ʼ (tutuq) | " | `` ` `` | ~ |
| `\` | ; | : | \ | \| |

AltGr + O, G, S, C ham ö, ğ, ş, ç beradi. Telefonda tutuq belgisi uçun `ç` ni bosib turing.

## Maxfiylik

- Android ilovasi internet ruxsatini söramaydi, yozganlaringizni heç kimga yubormaydi.
- Klaviatura tez-tez işlatadigan sözlaringizni taklif beriş uçun telefoningizning özida eslab qoladi. Buni sozlamalardan öçirsa böladi.
- Xato hisoboti (**About → Save log**) faqat özingiz saqlab, özingiz yuborsangiz boşqalarga boradi. 1.2 versiyadan boşlab unga yozilgan matn tuşmasligi uçun özgartirilgan.
- Windows, Linux va macOS versiyalari faqat tugmalar jadvali, fonda dastur işlamaydi.

## Nusxangiz asl ekanini tekşiriş

Faqat şu sahifadagi Releases bölimidan yuklab oling. Har bir relizda fayllarning SHA-256 kodi beriladi:

```powershell
Get-FileHash Ozbek-klaviatura-1.2.apk
```

APK imzosining SHA-256 barmoq izi:

```text
d3bfbf1710f0b071fd1f9bd936166fdc4506641c3ea10b5e04a91a09f7cd70e1
```

## Xato topdingizmi?

[Issues](https://github.com/KarimovProject/ozbek-klaviatura/issues) bölimida yozing: qaysi tizim, qaysi versiya va nima bölgani. Issues hammaga körinadi, şuning uçun parol, telefon raqami yoki şaxsiy yozişmalarni qöşmang.

## Litsenziya va minnatdorçilik

Kod [GPL-3.0](LICENSE) litsenziyasida. Android ilovasi [HeliBoard](https://github.com/HeliBorg/HeliBoard) 4.2 asosida yasalgan, uning mualliflariga rahmat. Özgarişlar röyxati: [android/README.md](android/README.md).

Özbekça luğat [uktamov-sh/alifbo](https://github.com/uktamov-sh/alifbo) loyihasining röyxatidan olingan va qayta işlangan: özbekça Vikipediya mualliflari, [CC BY-SA 4.0](android/LICENSE-CC-BY-SA-4.0).

Bu mustaqil işlanma, davlatning rasmiy klaviaturasi emas.
