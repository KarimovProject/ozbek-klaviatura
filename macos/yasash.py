"""macOS uchun 'Ozbek (yangi alifbo).keylayout' faylini yasaydi."""
import pathlib
T = 'ʼ'
rows = {  # kod: (oddiy, shift, option, option+shift)
 50:(T,'"','`','~'),18:'1!',19:'2@',20:'3#',21:'4$',23:'5%',22:'6^',26:'7&',28:'8*',25:'9(',29:'0)',27:'-_',24:'=+',
 33:'çÇ[{',30:'ğĞ]}',42:';:\\|',41:'şŞ;:',39:('ö','Ö',"'",'"'),43:',<',47:'.>',44:'/?',10:'§±',49:'  '}
rows.update({k:c+c.upper() for k,c in zip((12,13,14,15,17,16,32,34,35,0,2,3,4,38,40,37,6,7,9,11,45,46),'qwertyuipadfhjklzxvbnm')})
rows.update({31:'oOöÖ',5:'gGğĞ',1:'sSşŞ',8:'cCçÇ'})
us = {50:'`~',33:'[{',30:']}',42:'\\|',41:';:',39:'\'"'}   # Command bilan buyruqlar AQSh joylashuvida
ctl = {36:13,48:9,51:8,52:3,53:27,76:3,71:27,117:127,114:5,115:1,116:11,119:4,121:12,123:28,124:29,125:31,126:30,
       **dict.fromkeys((122,120,99,118,96,97,98,100,101,109,103,111,105,107,113,106,64,79,80,90),16)}
pad = {65:'.',67:'*',69:'+',75:'/',78:'-',81:'=',82:'0',83:'1',84:'2',85:'3',86:'4',87:'5',88:'6',89:'7',91:'8',92:'9'}
def ch(k, m):
    r = rows[k]
    if m == 'cmd': return us.get(k, r)[0]
    if m == 'cmdshift': return us.get(k, r)[1]
    i = {'base':0,'shift':1,'opt':2,'optshift':3,'caps':0,'capsopt':2}[m]
    if i >= len(r): i -= 2          # Option'da boshqa belgi yo'q: oddiy belgi
    if m[:4] == 'caps' and r[i].isalpha() and r[i] != T: return r[i].upper()
    return r[i]
def ctrl(k):
    c = us.get(k, rows[k])[0]
    return chr(ord(c) & 31) if c.isalpha() or c in '[]\\' else c
esc = lambda c: f'&#x{ord(c):04X};'
maps = ['base','shift','caps','opt','optshift','capsopt','cmd','cmdshift','ctrl']
o = ['<?xml version="1.1" encoding="UTF-8"?>','<!DOCTYPE keyboard SYSTEM "file://localhost/System/Library/DTDs/KeyboardLayout.dtd">',
     '<keyboard group="126" id="-19843" name="Özbek (yangi alifbo)" maxout="1">','<layouts><layout first="0" last="207" mapSet="k" modifiers="m"/></layouts>',
     '<modifierMap id="m" defaultIndex="0">']
mods = [[''],['anyShift caps?'],['caps'],['anyOption'],['anyOption anyShift caps?'],['anyOption caps'],
        ['command caps? anyOption?'],['command anyShift caps? anyOption?'],['anyControl anyShift? caps? anyOption? command?']]
for i, ms in enumerate(mods):
    o.append(f'<keyMapSelect mapIndex="{i}">' + ''.join(f'<modifier keys="{x}"/>' for x in ms) + '</keyMapSelect>')
o += ['</modifierMap>','<keyMapSet id="k">']
for i, m in enumerate(maps):
    o.append(f'<keyMap index="{i}">')
    keys = {k: (ctrl(k) if m == 'ctrl' else ch(k, m)) for k in rows}
    keys.update(pad); keys.update({k: chr(v) for k, v in ctl.items()})
    o += [f'<key code="{k}" output="{esc(c)}"/>' for k, c in sorted(keys.items())]
    o.append('</keyMap>')
o += ['</keyMapSet>','</keyboard>']
(pathlib.Path(__file__).parent / 'Ozbek (yangi alifbo).keylayout').write_text('\n'.join(o) + '\n', encoding='utf-8', newline='\n')
