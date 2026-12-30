"""Tarqatiladigan arxivni yig'adi: python arxiv.py"""
import zipfile, pathlib
h = pathlib.Path(__file__).resolve().parent
out = h.parent / 'Ozbek-klaviatura-1.0.zip'
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in ('Qollanma.html', 'Ornatish.cmd', 'Ochirish.cmd', 'klaviatura.ps1', 'kbduzyan.dll', 'kbduzyan.sha256'):
        i = zipfile.ZipInfo('Ozbek-klaviatura/' + n, (2026, 12, 30, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(i, (h / n).read_bytes())
print(out.name, out.stat().st_size)
