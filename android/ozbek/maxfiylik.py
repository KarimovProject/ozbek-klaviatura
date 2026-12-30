"""1.2: log va xato hisobotlariga yozilgan so'zlar tushmaydi. python3 maxfiylik.py <heliboard> (korinish.py dan keyin)"""
import sys, re, pathlib
R = pathlib.Path(sys.argv[1]); J = R / 'app/src/main/java/helium314/keyboard'
def sub(p, *pairs):
    s = p.read_text(encoding='utf-8')
    for a, b in pairs:
        if a not in s: raise SystemExit(f'topilmadi: {p}: {a!r}')
        s = s.replace(a, b)
    p.write_text(s, encoding='utf-8', newline='\n')
sub(J / 'latin/dictionary/ExpandableBinaryDictionary.java',
    ('"Cannot add unigram entry. word: " + word', '"Cannot add unigram entry"'),
    ('"Cannot remove unigram entry: " + word', '"Cannot remove unigram entry"'),
    ('"  NgramContext: " + ngramContext + ", word: " + word', '"  Cannot add ngram entry"'))
p = J / 'latin/dictionary/ExpandableBinaryDictionary.java'; s = p.read_text(encoding='utf-8')
s, n = re.subn(r'"Cannot update counter\. word: " \+ word.*?\);', '"Cannot update counter");', s, flags=re.S); assert n == 1
p.write_text(s, encoding='utf-8', newline='\n')
sub(J / 'latin/DictionaryFacilitatorImpl.kt', ('to add word \\"$word\\" to', 'to add a word to'), ('to remove word \\"$word\\" to', 'to remove a word from'))
sub(J / 'latin/makedict/Ver4DictEncoder.java', ('"Cannot add unigram entry for " + wordProperty.mWord', '"Cannot add unigram entry"'))
sub(R / 'app/build.gradle.kts', ('versionCode = 2\n', 'versionCode = 3\n'), ('versionName = "1.1"', 'versionName = "1.2"'))
print('maxfiylik tayyor')
sub(J / 'latin/RichInputConnection.java', ('"did set " + text + ", but got " + mIC.getTextBeforeCursor(text.length(), 0) + " as last character"', '"composing text was not set correctly"'))
# "Dastur haqida" bo'limidagi havolalar shu loyihaga olib boradi
U = 'https://github.com/KarimovProject/ozbek-klaviatura'
sub(J / 'latin/common/Constants.kt',
    ('    const val LICENSE = "$GITHUB/blob/main/LICENSE"', f'    const val PROJECT = "{U}"\n    const val LICENSE = "$PROJECT/blob/main/LICENSE"'),
    ('COMMUNITY_LINKS = "$GITHUB#to-community"', 'COMMUNITY_LINKS = "$PROJECT/issues"'))
sub(J / 'settings/screens/AboutScreen.kt', ('Links.GITHUB.toUri()', 'Links.PROJECT.toUri()'))
