"""Özbek (yangi alifbo) Windows klaviaturasini yig'adi: python yasash.py -> kbduzyan.dll (x64)."""
import struct, hashlib, pathlib

BASE, NONE = 0x180000000, 0xF000
CAPS, CAPS_ALTGR = 1, 4
TUTUQ = 'ʼ'  # U+02BC

# --- Joylashuv: VK -> (oddiy, Shift, AltGr, AltGr+Shift). O'zgartirish uchun shu yerni tahrirlang.
YANGI = {
    0xBA: ('ş', 'Ş', ';', ':'),    # ;
    0xDE: ('ö', 'Ö', "'", '"'),    # '
    0xC0: (TUTUQ, '"', '`', '~'),  # `
    ord('O'): ('o', 'O', 'ö', 'Ö'), ord('G'): ('g', 'G', 'ğ', 'Ğ'),
    ord('S'): ('s', 'S', 'ş', 'Ş'), ord('C'): ('c', 'C', 'ç', 'Ç'),
}
# Ctrl belgisi ham bor tugmalar: oxirgi ustunlar Ctrl, Ctrl+Shift
CTRL5 = {
    0xDB: ('ç', 'Ç', '[', '{', 0x1B), 0xDD: ('ğ', 'Ğ', ']', '}', 0x1D), 0xDC: (';', ':', '\\', '|', 0x1C),
    0xE2: ('\\', '|', NONE, NONE, 0x1C), 0x08: (8, 8, NONE, NONE, 0x7F), 0x1B: (0x1B, 0x1B, NONE, NONE, 0x1B),
    0x0D: (13, 13, NONE, NONE, 10), 0x20: (' ', ' ', NONE, NONE, ' '), 0x03: (3, 3, NONE, NONE, 3),
}
CTRL6 = {0x32: ('2', '@', NONE, NONE, NONE, 0), 0x36: ('6', '^', NONE, NONE, NONE, 0x1E), 0xBD: ('-', '_', NONE, NONE, NONE, 0x1F)}
ODDIY = {ord(a): (a, b) for a, b in zip('13457890', '!#$%&*()')}
ODDIY[0xBB] = ('=', '+')
ODDIY.update({ord(c): (c.lower(), c) for c in 'QWERTYUIPADFHJKLZXVBNM'})
ODDIY.update({0xBC: (',', '<'), 0xBE: ('.', '>'), 0xBF: ('/', '?'), 0x6E: ('.', '.'), 9: (9, 9),
              0x6B: ('+', '+'), 0x6F: ('/', '/'), 0x6A: ('*', '*'), 0x6D: ('-', '-')})
RAQAM = {0x60 + i: (str(i),) for i in range(10)}  # oxirida turishi shart
JADVALLAR = [(4, YANGI), (5, CTRL5), (6, CTRL6), (2, ODDIY), (1, RAQAM)]
MODS = [0, 1, 4, 5, 15, 15, 2, 3]  # Shift=1 Ctrl=2 Alt=4 -> ustun

# --- Standart skan-kodlar (AQSh klaviaturasi bilan bir xil)
VSC = [int(x, 16) for x in '''ff 1b 31 32 33 34 35 36 37 38 39 30 bd bb 8 9 51 57 45 52 54 59 55 49 4f 50 db dd d a2 41 53 44 46 47 48 4a 4b 4c
ba de c0 a0 dc 5a 58 43 56 42 4e 4d bc be bf 1a1 26a a4 20 14 70 71 72 73 74 75 76 77 78 79 390 291 c24 c26 c21 6d c25 c0c c27 6b c23 c28 c22
c2d c2e 2c ff e2 7a 7b c ee f1 ea f9 f5 f3 ff ff fb 2f 7c 7d 7e 7f 80 81 82 83 84 85 86 ed ff e9 ff c1 ff ff 87 ff ff ff ff eb 9 ff c2'''.split()]
E0 = [tuple(int(y, 16) for y in x.split(':')) for x in '''10:1b1 19:1b0 1d:1a3 20:1ad 21:1b7 22:1b3 24:1b2 2e:1ae 30:1af 32:1ac 35:16f 37:12c
38:1a5 47:124 48:126 49:121 4b:125 4d:127 4f:123 50:128 51:122 52:12d 53:12e 5b:15b 5c:15c 5d:15d 5f:15f 65:1aa 66:1ab 67:1a8 68:1a9 69:1a7
6a:1a6 6b:1b6 6c:1b4 6d:1b5 1c:10d 46:103'''.split()]
E1 = [(0x1D, 0x13)]
NOM = {1: 'Esc', 14: 'Backspace', 15: 'Tab', 28: 'Enter', 29: 'Ctrl', 42: 'Shift', 54: 'Right Shift', 55: 'Num *', 56: 'Alt', 57: 'Space',
       58: 'Caps Lock', **{59 + i: f'F{i+1}' for i in range(10)}, 69: 'Pause', 70: 'Scroll Lock', 71: 'Num 7', 72: 'Num 8', 73: 'Num 9',
       74: 'Num -', 75: 'Num 4', 76: 'Num 5', 77: 'Num 6', 78: 'Num +', 79: 'Num 1', 80: 'Num 2', 81: 'Num 3', 82: 'Num 0', 83: 'Num Del',
       84: 'Sys Req', 87: 'F11', 88: 'F12'}
NOM_E0 = {28: 'Num Enter', 29: 'Right Ctrl', 53: 'Num /', 55: 'Prnt Scrn', 56: 'AltGr', 69: 'Num Lock', 70: 'Break', 71: 'Home', 72: 'Up',
          73: 'Page Up', 75: 'Left', 77: 'Right', 79: 'End', 80: 'Down', 81: 'Page Down', 82: 'Insert', 83: 'Delete', 91: 'Left Windows',
          92: 'Right Windows', 93: 'Application'}


class Data:
    """.data bo'limi; ko'rsatkichlar joyi .reloc uchun yozib boriladi."""
    def __init__(s, rva): s.rva, s.b, s.rel = rva, bytearray(), []
    def add(s, raw, ptrs=()):
        s.b += bytes(-len(s.b) % 8)
        r = s.rva + len(s.b); s.b += raw
        s.rel += [r + p for p in ptrs]
        return r


def kod(c): return c if isinstance(c, int) else ord(c)
def attr(vk, qator):
    a = CAPS if isinstance(qator[0], str) and qator[0].isalpha() and qator[0] != TUTUQ else 0
    return a | (CAPS_ALTGR if len(qator) > 2 and isinstance(qator[2], str) and qator[2].isalpha() else 0)


def yig():
    D = Data(0x2000)
    D.add(bytes(104))  # KBDTABLES o'rni
    V = lambda r: BASE + r
    vk2bit = D.add(bytes([0x10, 1, 0x11, 2, 0x12, 4, 0, 0]))
    mod = D.add(struct.pack('<QH', V(vk2bit), 7) + bytes(MODS), [0])
    top, ptr = b'', []
    for n, t in JADVALLAR:
        raw = b''.join(struct.pack(f'<BB{n}H', vk, attr(vk, q), *map(kod, q)) for vk, q in t.items()) + bytes(2 + 2 * n)
        ptr.append(len(top)); top += struct.pack('<QBB6x', V(D.add(raw)), n, 2 + 2 * n)
    vk2w = D.add(top + bytes(16), ptr)
    def nomlar(m):
        raw = b''.join(struct.pack('<B7xQ', k, V(D.add(v.encode('utf-16le') + b'\0\0'))) for k, v in sorted(m.items()))
        return D.add(raw + bytes(16), [16 * i + 8 for i in range(len(m))])
    n0, n1 = nomlar(NOM), nomlar(NOM_E0)
    vsc = D.add(struct.pack(f'<{len(VSC)}H', *VSC))
    ext = lambda t: D.add(b''.join(struct.pack('<BxH', *x) for x in t) + bytes(4))
    e0, e1 = ext(E0), ext(E1)
    D.b[:104] = struct.pack('<7QB7xQQIBBxxQII', V(mod), V(vk2w), 0, V(n0), V(n1), 0, V(vsc), len(VSC), V(e0), V(e1),
                            0x10001, 0, 0, 0, 0, 0)  # 0x10001 = KBD_VERSION 1, KLLF_ALTGR
    D.rel += [0x2000 + i for i in (0, 8, 24, 32, 48, 64, 72)]
    # eksport: KbdLayerDescriptor, ordinal 1
    dn, fn = D.add(b'kbduzyan.dll\0'), D.add(b'KbdLayerDescriptor\0')
    ef, en, eo = D.add(struct.pack('<I', 0x1010)), D.add(struct.pack('<I', fn)), D.add(bytes(2))
    exp = D.add(struct.pack('<IIHHIIIIIII', 0, 0, 0, 0, dn, 1, 1, 1, ef, en, eo))
    text = bytes(16) + b'\x48\x8d\x05' + struct.pack('<i', 0x2000 - 0x1017) + b'\xc3'  # lea rax,[KBDTABLES]; ret
    rel = b''
    for page in sorted({r & ~0xFFF for r in D.rel}):
        e = [0xA000 | (r & 0xFFF) for r in sorted(D.rel) if r & ~0xFFF == page]
        e += [0] * (len(e) % 2)
        rel += struct.pack(f'<II{len(e)}H', page, 8 + 2 * len(e), *e)
    up = lambda n: (n + 0xFFF) & ~0xFFF
    rr = 0x2000 + up(len(D.b))
    secs = [(b'.text', 0x1000, text, 0x60000020), (b'.data', 0x2000, bytes(D.b), 0x40000040), (b'.reloc', rr, rel, 0x42000040)]
    img = rr + up(len(rel))
    dirs = [(0, 0)] * 16; dirs[0] = (exp, 40); dirs[5] = (rr, len(rel))
    opt = struct.pack('<HBBIIIIIQII6HIIIIHHQQQQII', 0x20B, 14, 0, 0x1000, up(len(D.b)) + up(len(rel)), 0, 0, 0x1000, BASE, 0x1000, 0x1000,
                      10, 0, 10, 0, 10, 0, 0, img, 0x1000, 0, 1, 0x4160, 0x40000, 0x1000, 0x100000, 0x1000, 0, 16)
    opt += b''.join(struct.pack('<II', *d) for d in dirs)
    dos = bytearray(64); dos[:2] = b'MZ'; struct.pack_into('<I', dos, 0x3C, 64)
    h = bytes(dos) + b'PE\0\0' + struct.pack('<HHIIIHH', 0x8664, 3, 0, 0, 0, len(opt), 0x2022) + opt
    for n, va, raw, c in secs: h += struct.pack('<8s6IHHI', n, len(raw), va, up(len(raw)), va, 0, 0, 0, 0, c)
    out = bytearray(h.ljust(0x1000, b'\0') + b''.join(raw.ljust(up(len(raw)), b'\0') for _, _, raw, _ in secs))
    ck = 0
    for i in range(0, len(out), 2): ck += out[i] | out[i+1] << 8; ck = (ck & 0xFFFF) + (ck >> 16)
    struct.pack_into('<I', out, 64 + 24 + 64, ck + len(out))
    return bytes(out)


if __name__ == '__main__':
    here = pathlib.Path(__file__).parent
    b = yig(); (here / 'kbduzyan.dll').write_bytes(b)
    h = hashlib.sha256(b).hexdigest(); (here / 'kbduzyan.sha256').write_text(h)
    print(len(b), h)
