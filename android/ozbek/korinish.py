"""1.1: körinişni Samsung klaviaturasiga yaqinlaştiradi. python3 korinish.py <heliboard> (ozgartir.py dan keyin)"""
import sys, pathlib
R = pathlib.Path(sys.argv[1]); M = R / 'app/src/main'; J = M / 'java/helium314/keyboard'
def sub(p, *pairs, after=''):
    s = p.read_text(encoding='utf-8'); i = s.index(after); head, s = s[:i], s[i:]
    for a, b in pairs:
        if a not in s: raise SystemExit(f'topilmadi: {p}: {a!r}')
        s = s.replace(a, b)
    p.write_text(head + s, encoding='utf-8', newline='\n')

sub(J / 'latin/settings/Defaults.kt',
    ('PREF_THEME_KEY_BORDERS = false', 'PREF_THEME_KEY_BORDERS = true'),
    ('PREF_THEME_COLORS_NIGHT = KeyboardTheme.THEME_DARK', 'PREF_THEME_COLORS_NIGHT = KeyboardTheme.THEME_BLACK'),
    ('PREF_ACCENT_SHIFTED_ICON = false', 'PREF_ACCENT_SHIFTED_ICON = true'),
    ('PREF_SHOW_NUMBER_ROW = false', 'PREF_SHOW_NUMBER_ROW = true'),
    ('PREF_AUTO_SHOW_TOOLBAR = false', 'PREF_AUTO_SHOW_TOOLBAR = true'),
    ('PREF_AUTO_HIDE_TOOLBAR = false', 'PREF_AUTO_HIDE_TOOLBAR = true'))
# Burçakdagi mayda belgilar: faqat Ç ustidagi tutuq qoladi (bosib turiş avvalgidek işlaydi)
sub(J / 'latin/utils/PopupKeysUtils.kt',
    ('POPUP_KEYS_LABEL_DEFAULT = POPUP_KEYS_NUMBER + Separators.KV + true', 'POPUP_KEYS_LABEL_DEFAULT = POPUP_KEYS_NUMBER + Separators.KV + false'),
    ('        POPUP_KEYS_SYMBOLS + Separators.KV + true + Separators.ENTRY + POPUP_KEYS_LANGUAGE + Separators.KV + false',
     '        POPUP_KEYS_SYMBOLS + Separators.KV + false + Separators.ENTRY + POPUP_KEYS_LANGUAGE + Separators.KV + false'))
sub(J / 'latin/utils/ToolbarUtils.kt', ('listOf(SETTINGS, VOICE, CLIPBOARD,', 'listOf(EMOJI, CLIPBOARD, SETTINGS, VOICE,'))
# Qora mavzuda Enter ham boşqa tugmalar rangida
sub(J / 'latin/common/Colors.kt',
    ('actionKeyStateList = if (themeStyle == STYLE_HOLO) functional', 'actionKeyStateList = if (themeStyle == STYLE_HOLO || background == Color.BLACK) functional'),
    ('            themeStyle == STYLE_HOLO -> keyTextFilter', '            themeStyle == STYLE_HOLO || background == Color.BLACK -> keyTextFilter'), after='class DefaultColors')
sub(J / 'latin/common/LocaleUtils.kt', ('            "en-US" -> R.string.subtype_en_US\n', '            "uz-UZ", "uz" -> R.string.subtype_uz_new\n            "en-US" -> R.string.subtype_en_US\n'))
sub(M / 'res/values/donottranslate.xml', ('    <string name="english_ime_name"', '    <string name="subtype_uz_new" translatable="false">Özbek</string>\n    <string name="english_ime_name"'))
X = '<?xml version="1.0" encoding="utf-8"?>\n<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">\n    <solid android:color="@color/key_background_normal_lxx_base_border" />\n    <corners android:radius="8dp" />\n</shape>\n'
for n in ('normal', 'pressed'): (M / f'res/drawable/btn_keyboard_key_{n}_lxx_base_border.xml').write_text(X, encoding='utf-8', newline='\n')
sub(M / 'res/values/config.xml', ('config_default_keyboard_height">205.6dp', 'config_default_keyboard_height">225dp'),
    ('config_key_vertical_gap_holo">3.527%p', 'config_key_vertical_gap_holo">4.2%p'), ('config_key_horizontal_gap_holo">1.089%p', 'config_key_horizontal_gap_holo">1.35%p'))
sub(R / 'app/build.gradle.kts', ('versionCode = 1\n', 'versionCode = 2\n'), ('versionName = "1.0"', 'versionName = "1.1"'))
print('koriniş tayyor')
