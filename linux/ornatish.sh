#!/bin/sh
# Ornatish: sudo sh ornatish.sh      Olib tashlash: sudo sh ornatish.sh ochirish
set -e
X="${XKB_DIR:-/usr/share/X11/xkb}"
D=$(cd "$(dirname "$0")" && pwd)
[ -d "$X/symbols" ] || { echo "XATO: $X topilmadi"; exit 1; }
[ -w "$X/symbols" ] || { echo "Administrator huquqi kerak: sudo sh ornatish.sh"; exit 1; }
command -v python3 >/dev/null || { echo "XATO: python3 kerak"; exit 1; }
python3 - "$X" "${1:-ornatish}" <<'P'
import sys, re, os, shutil
x, amal = sys.argv[1:3]
B = '''    <layout><!-- ozbek-klaviatura -->
      <configItem>
        <name>ozbek</name>
        <shortDescription>uz</shortDescription>
        <description>Özbek (yangi alifbo)</description>
        <countryList><iso3166Id>UZ</iso3166Id></countryList>
        <languageList><iso639Id>uzb</iso639Id></languageList>
      </configItem>
    </layout>
'''
for n in ('evdev.xml', 'base.xml'):
    p = os.path.join(x, 'rules', n)
    if not os.path.exists(p) or (os.path.islink(p) and n == 'base.xml'): continue
    s = open(p, encoding='utf-8').read()
    t = s.replace(B, '')
    if amal != 'ochirish':
        if '  </layoutList>' not in t: sys.exit(f'XATO: {p} kutilgan shaklda emas')
        t = t.replace('  </layoutList>', B + '  </layoutList>', 1)
    if t != s:
        tmp = p + '.ozbek-yangi'
        shutil.copy(p, tmp); open(tmp, 'w', encoding='utf-8').write(t); os.replace(tmp, p)
P
if [ "$1" = ochirish ]; then rm -f "$X/symbols/ozbek"; echo "Klaviatura olib tashlandi."
else install -m 644 "$D/ozbek" "$X/symbols/ozbek"; echo "Tayyor. Tizimdan chiqib qayta kiring, keyin sozlamalardan Özbek (yangi alifbo) ni qo'shing."; fi
