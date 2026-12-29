#!/usr/bin/env python3
"""Lost Cat Part 5-6 sahneleri. Yeni bileşenler: lost_poster (köpek/oğlan/Cass), name_sheet, archive, front_page, cass_cat (gazete fotoğrafı)."""
import json
from gen import *
from gen_ep03_04 import *

FILT = ('<defs><filter id="news"><feColorMatrix type="matrix" values=".33 .5 .12 0 .05 .30 .48 .11 0 .04 .25 .41 .10 0 .02 0 0 0 1 0"/></filter>'
        '<filter id="fade"><feColorMatrix type="saturate" values=".62"/></filter></defs>')
FRAME = '<rect x="-130" y="-120" width="260" height="240" fill="none" stroke="#2a2018" stroke-width="5"/>'


def photo(inner, bg='#7d8796'):
    return f'<g clip-path="url(#photo)"><rect x="-130" y="-120" width="260" height="240" fill="{bg}"/>{inner}</g>' + FRAME


def dog_photo():
    return photo('<rect x="-130" y="70" width="260" height="60" fill="#c8cfd8"/><path d="M-62 130 Q-66 50 -28 24 H28 Q66 50 62 130Z" fill="#6b4a32"/><path d="M-20 130 Q0 40 20 130Z" fill="#d8c9a8"/><ellipse cx="0" cy="-22" rx="50" ry="54" fill="#7a5638"/>'
                 '<path d="M-38 -62 Q-92 -58 -80 26 Q-54 28 -44 -16Z M38 -62 Q92 -58 80 26 Q54 28 44 -16Z" fill="#4a3222"/><ellipse cx="0" cy="4" rx="25" ry="19" fill="#d8c9a8"/><ellipse cx="0" cy="-5" rx="10" ry="7" fill="#1c1a18"/><circle cx="-19" cy="-32" r="7" fill="#111"/><circle cx="19" cy="-32" r="7" fill="#111"/><path d="M-40 40 Q0 56 40 40" stroke="#c22a2a" stroke-width="11" fill="none"/>')


def boy2_photo():
    k = kid(0, 235, .85, bag=False)
    for a, b in (('#2b3f66', '#6a5a3a'), ('#1e2d4c', '#4a3e26'), ('#e8efc0', '#8a7850'), ('#a83a32', '#3a5a6a'), ('#7a2620', '#2a4452'), ('#c9554c', '#5a7a8a')):
        k = k.replace(a, b)
    return photo(k, '#8a8272')


def cass_photo():
    return photo('<rect x="-130" y="60" width="260" height="70" fill="#c8cfd8"/>' + cass(0, 262, .92), '#5c6a84')


def lost_poster(x, y, s, rot, title, ph, line='HAVE YOU SEEN ME?', name='', dim=0):
    p = poster(x, y, s, rot, ph, title=title, line=line, dim=dim)
    p = p.replace('font-size="96"', f'font-size="{96 if len(title) < 8 else 90}"')
    return p.replace('555-0142', name).replace('font-size="58"', 'font-size="72"' if name else 'font-size="58"')


def name_sheet(x, y, s, rot=0):
    """Boş ilan; altta mürekkeple okunmayan bir imza (anlatıcının adı hiç söylenmez)."""
    return (blank_sheet(x, y, s, rot) + f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            '<path d="M-92 182 q10 -52 22 -40 q8 12 -10 42 q22 -30 34 -26 q8 6 -4 22 q14 4 22 -20 q8 -12 14 4 q-2 18 10 14 q14 -10 18 -40 q6 -18 10 -4 q-4 30 -10 46 q16 -24 26 -18 q6 10 0 18 q18 0 26 -14" stroke="#a8231f" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M-104 204 Q0 194 118 202" stroke="#a8231f" stroke-width="4" fill="none"/></g>')


def coat_bg(dim=.45):
    P = [(150, 240, -7, 'LOST'), (560, 170, 5, 'MISSING'), (960, 300, -4, 'LOST'), (90, 760, 6, 'MISSING'), (1010, 800, -8, 'LOST'), (120, 1290, 4, 'LOST'), (560, 1420, -3, 'MISSING'), (980, 1330, 7, 'LOST'), (300, 1760, -6, 'LOST'), (800, 1790, 5, 'MISSING')]
    who = '<circle cx="0" cy="-30" r="46" fill="#1c1a18"/><path d="M-90 120 Q-80 20 0 20 Q80 20 90 120Z" fill="#1c1a18"/>'
    return '<rect width="1080" height="1920" fill="#0b0a0c"/>' + ''.join(lost_poster(x, y, 1.12, r, t, photo(who, '#8a8272'), dim=dim) for x, y, r, t in P)


def sleeves(y=1330, w=1.0):
    """Sayfayı tutan iki el (lacivert mont, reflektör)."""
    h = '<path d="M-150 720 L-30 120" stroke="#2b3f66" stroke-width="170"/><path d="M-160 320 L20 356" stroke="#e8efc0" stroke-width="26"/><ellipse cx="0" cy="50" rx="82" ry="86" fill="#c9b8a6"/><path d="M24 0 L78 -74" stroke="#c9b8a6" stroke-width="52" stroke-linecap="round"/><path d="M66 -84 q18 -14 26 6" stroke="#a8967e" stroke-width="5" fill="none"/>'
    return f'<g transform="translate(200,{y})">{h}</g><g transform="translate(880,{y}) scale(-1,1)">{h}</g>'


# ---------------- arşiv ----------------
def archive():
    o = '<rect width="1080" height="1920" fill="#1d1a22"/>' + ''.join(f'<path d="M0 {90 + i * 90} H1080 " stroke="#17141b" stroke-width="7"/>' for i in range(14))
    yrs = ['1988', '1990', '1991', '1993', '1995', '1996', '1998', '2001', '2004', '1985', '1987', '1989']
    n = 0
    for sx in (20, 740):
        o += f'<rect x="{sx}" y="230" width="320" height="1010" fill="#2c211a"/>'
        for r in range(4):
            yy = 262 + r * 240
            o += f'<rect x="{sx + 16}" y="{yy}" width="288" height="212" fill="#0f0b0c"/>'
            for c in range(2):
                bx = sx + 26 + c * 138
                o += (f'<rect x="{bx}" y="{yy + 46}" width="128" height="166" fill="{"#8a6a44" if (r + c) % 2 else "#7a5c3a"}"/><rect x="{bx - 4}" y="{yy + 38}" width="136" height="32" fill="#9a7a50"/>'
                      f'<rect x="{bx + 20}" y="{yy + 98}" width="88" height="54" fill="#e8dfc8"/>' + text(bx + 64, yy + 140, yrs[n % 12], 44, '#1a1410'))
                n += 1
    o += ('<rect y="1240" width="1080" height="680" fill="#141118"/><path d="M540 0 V250" stroke="#050406" stroke-width="8"/><path d="M450 320 L500 240 H580 L630 320Z" fill="#33463f"/><ellipse cx="540" cy="322" rx="60" ry="15" fill="#fffbd0"/>'
          '<path d="M480 322 L230 1300 H850 L600 322Z" fill="#f4ff9a" opacity=".10"/><circle cx="540" cy="420" r="620" fill="url(#warm)"/>')
    return o


def cass_cat():
    """1996 fotoğrafı: Cass'in kucağında aynı kedi. 260x240 kare."""
    c = cass(0, 212, .84).replace('<rect x="34" y="-160" width="84" height="76" rx="8" fill="#d8ceb0"/>', '')
    return (FILT + '<g clip-path="url(#photo)"><g filter="url(#news)"><rect x="-130" y="-120" width="260" height="240" fill="#6a7690"/><path d="M-130 30 L-60 -20 L0 30 L70 -30 L130 20 V120 H-130Z" fill="#3a4258"/>' + c + '</g>'
            '<g filter="url(#fade)">' + cat(0, 113, .37) + '</g><g filter="url(#news)"><path d="M-62 12 Q-84 112 -36 116 M62 12 Q84 112 40 118" stroke="#3f5f45" stroke-width="24" fill="none" stroke-linecap="round"/></g></g>' + FRAME)


def front_page(x, y, s=1.0, rot=0):
    """Gazete ön sayfası 760x1020, merkez (x,y)."""
    lines = lambda lx, ly, n, w: ''.join(f'<path d="M{lx} {ly + i * 17} h{w - (40 if i % 5 == 4 else 0)}" stroke="#6a6250" stroke-width="6"/>' for i in range(n))
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-366" y="-496" width="760" height="1020" fill="#000" opacity=".5"/><rect x="-380" y="-510" width="760" height="1020" fill="#ddd2b4"/>'
            + text(0, -432, 'THE MARROW LANE POST', 62, '#1a1410', 'Special Elite', extra='textLength="690" lengthAdjust="spacingAndGlyphs"') + '<path d="M-350 -412 H350 M-350 -366 H350" stroke="#1a1410" stroke-width="4"/>' + text(0, -375, 'THURSDAY, JANUARY 2, 1997', 36, '#1a1410')
            + text(0, -240, 'PAPERGIRL, 17,', 140, '#1a1410') + text(0, -108, 'MISSING', 160, '#a8231f') + f'<g transform="translate(-110,126) scale(1.72)">{cass_cat()}</g>' + lines(140, -70, 24, 200) + text(-110, 384, 'CASS, WITH A STRAY CAT', 40, '#1a1410')
            + lines(-340, 412, 5, 330) + lines(20, 412, 5, 320) + '<path d="M-380 0 H380" stroke="#c4b890" stroke-width="4"/></g>')


# ---------------- bölümler ----------------
def ep05():
    S = {}
    S['s1'] = open(os.path.join(HERE, 'ep04-s8.svg')).read()
    S['hook'] = svg('<rect width="1080" height="1920" fill="#0a0508"/>' + coat_bg(.5) + '<circle cx="540" cy="760" r="820" fill="url(#redg)" opacity=".7"/>' + owner_head(600, 760, 4.6, 24) + '<path d="M120 1920 L190 1500 M190 1500 L130 1230 M190 1500 L230 1200 M190 1500 L330 1260" stroke="#050406" stroke-width="48" stroke-linecap="round" fill="none"/>' + bell(330, 1390, 3))
    S['s2'] = svg(street((0, 0, 0, 0)) + '<circle cx="640" cy="560" r="420" fill="url(#redg)" opacity=".4"/>' + owner(660, 1000, .45, dark=.35) + kid(360, 1440, 1.75, mood='scared') + flashlight(505, 1190, 1.7, 20) + snow(30, .35))
    S['s3'] = svg(street((0, 0, 0, 0)) + '<circle cx="700" cy="420" r="640" fill="url(#redg)" opacity=".5"/>' + owner(690, 1520, 1.22, dark=.12) + kid(235, 1470, 1.4, mood='scared') + ''.join(f'<path d="M{480 + i * 70} {1530 + i * 12} q40 -14 90 0" stroke="#d8ceb0" stroke-width="7" fill="none" opacity=".6"/>' for i in range(6)))
    S['s4'] = svg(coat_bg(.55) + lost_poster(400, 425, 1.55, -5, 'LOST DOG', dog_photo()) + lost_poster(690, 1125, 1.55, 5, 'LOST BOY', boy2_photo()))
    S['s5'] = svg(coat_bg(.6) + '<circle cx="540" cy="760" r="760" fill="url(#warm)" opacity=".5"/>' + lost_poster(540, 740, 2.05, -2, 'LOST GIRL', cass_photo(), name='CASS'))
    S['s6'] = svg(street((0, 0, 0, 0)) + '<circle cx="560" cy="470" r="720" fill="url(#redg)" opacity=".5"/>' + '<g transform="translate(1000,1730) scale(1.5)">' + owner(0, 0, 1, dark=.2, arm=False).split('<g transform="translate(0,-930)', 1)[0] + '</g></g>' +
                  owner_head(560, 440, 2.3, -56) + '<path d="M900 900 Q800 700 730 830" stroke="#050406" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M730 830 l-50 70 M730 830 l-6 90 M730 830 l40 80" stroke="#050406" stroke-width="16" stroke-linecap="round"/>' +
                  '<path d="M610 960 q-50 40 -10 90 M770 960 q40 50 0 100" stroke="#e8dfc8" stroke-width="7" fill="none" opacity=".6"/>' + blank_sheet(680, 1130, .55, 22) + kid(270, 1480, 1.5, mood='scared'))
    S['s7'] = svg(street((1, 1, 1, 1)) + '<circle cx="690" cy="1180" r="330" fill="url(#warm)"/><g transform="translate(690,1190) scale(1,.5) rotate(-14)">' + blank_sheet(0, 0, .75) + '</g>' + kid(330, 1440, 1.5, 'back') + snow(40, .5))
    S['s8'] = svg('<g opacity=".6">' + street() + '</g>' + '<circle cx="540" cy="760" r="800" fill="url(#warm)" opacity=".5"/>' + name_sheet(540, 740, 2.05, -1) + sleeves(1250))
    return S


def ep06(e5):
    S = {'s1': e5['s8']}
    S['hook'] = svg('<rect width="1080" height="1920" fill="#0b0508"/><circle cx="540" cy="620" r="860" fill="url(#redg)" opacity=".6"/>' + owner_head(540, 520, 3.7, -14) + '<path d="M250 1290 Q100 1500 0 1920 H1080 Q980 1500 830 1290 Q540 1180 250 1290Z" fill="#050406"/>' + cat(540, 1960, 3.6, alert=True).replace('#d9f06a', '#ff3b3b'))
    S['s2'] = svg(archive() + kid(540, 1450, 1.95, mood='calm'))
    box = lambda x, y, yr, hot=False: (f'<g transform="translate({x},{y})"><rect x="-150" y="-60" width="300" height="640" rx="8" fill="{"#e8dfc8" if hot else "#a88c60"}"/><path d="M-150 -60 h300 v20 h-300Z" fill="{"#fffbe8" if hot else "#c4a878"}"/><rect x="-110" y="0" width="220" height="116" fill="#f3efe6"/>' + text(0, 94, yr, 100, '#a8231f' if hot else '#1a1410') + '</g>')
    S['s3'] = svg('<rect width="1080" height="1920" fill="#17131a"/><circle cx="540" cy="620" r="820" fill="url(#warm)"/>' + box(190, 380, '1994') + box(890, 400, '1998') + box(230, 620, '1995') + box(850, 630, '1996') + '<g transform="rotate(-4 540 700)">' + box(540, 700, '1997', True) + '</g>'
                  '<path d="M0 1130 H1080 V1920 H0Z" fill="#6b4c2c"/><path d="M0 1130 H1080 V1166 H0Z" fill="#8a6640"/><rect x="330" y="1210" width="420" height="80" fill="#e8dfc8"/>' + text(540, 1276, 'ARCHIVE', 74, '#1a1410', extra='letter-spacing="8"') +
                  '<path d="M1100 800 L800 940" stroke="#2b3f66" stroke-width="130"/><path d="M930 812 L978 920" stroke="#e8efc0" stroke-width="24"/><ellipse cx="770" cy="955" rx="66" ry="62" fill="#c9b8a6"/>' + ''.join(f'<path d="M750 {920 + i * 30} L660 {912 + i * 32}" stroke="#c9b8a6" stroke-width="28" stroke-linecap="round"/>' for i in range(4)))
    S['s4'] = svg('<rect width="1080" height="1920" fill="#231a16"/>' + ''.join(f'<path d="M0 {120 + i * 210} H1080" stroke="#1a1310" stroke-width="8"/>' for i in range(9)) + '<circle cx="540" cy="760" r="820" fill="url(#warm)" opacity=".7"/>' + front_page(540, 770, 1.16, -1.5))
    half = lambda cid, x, inner: f'<defs><clipPath id="{cid}"><rect x="{x}" width="540" height="1920"/></clipPath></defs><g clip-path="url(#{cid})">{inner}</g>'
    S['s5'] = svg(half('hl', 0, f'<g transform="translate(-270,0)">{street()}</g><rect width="540" height="1920" fill="#7a5a2a" opacity=".3"/>' + cass(270, 1310, 1.7)) + half('hr', 540, f'<g transform="translate(270,0)">{street()}</g>' + kid(810, 1310, 1.7)) +
                  '<rect x="534" width="12" height="1920" fill="#05040b"/>' + text(275, 440, 'CASS, 1996', 96, '#f4e6b8') + text(805, 440, 'ME, NOW', 96, '#f4ff9a') + snow(50, .5))
    S['s6'] = svg('<rect width="1080" height="1920" fill="#ddd2b4"/><rect width="1080" height="1920" fill="#0a0a14" opacity=".45"/><circle cx="540" cy="780" r="820" fill="url(#warm)" opacity=".7"/>' + f'<g transform="translate(540,760) rotate(1.5) scale(3.7)">{cass_cat()}</g>')
    S['s7'] = svg(FILT + '<rect width="1080" height="1920" fill="#4a463c"/><g filter="url(#news)"><path d="M-40 300 Q540 60 1120 300 V1920 H-40Z" fill="#3f5f45"/><path d="M200 0 Q540 260 880 0" stroke="#d8b23a" stroke-width="150" fill="none"/></g><g filter="url(#fade)">' + cat(490, 1270, 4.3) + text(490, 767, 'BISCUIT', 36, '#3a2c08') + '</g>'
                  '<ellipse cx="682" cy="1170" rx="165" ry="150" fill="none" stroke="#ff3b3b" stroke-width="18"/>')
    S['s8'] = svg(bedroom() + cat(600, 1120, 1.35, alert=True) + kid(270, 1500, 1.6, 'back', bag=False) + front_page(445, 1330, .24, 10))
    S['s9'] = svg('<rect width="1080" height="1920" fill="#2a2636"/><circle cx="540" cy="700" r="900" fill="url(#redg)" opacity=".5"/>' + '<g opacity=".8"><path d="M190 1300 Q250 800 420 640 H660 Q830 800 890 1300Z" fill="#050406"/>' + owner_head(540, 420, 2.5, -14) + '</g>'
                  f'<g transform="translate(0,1210)">{blanket(1120, 740, 62)}</g><rect y="1210" width="1080" height="740" fill="#0a0814" opacity=".35"/>' + cat(540, 1300, 2.15, alert=True) + text(540, 1048, 'BISCUIT', 18, '#3a2c08'))
    return S


V5 = [('s1', 'in', ['red', 'shake'], "The bell was WALKING."),
      ('s2', 'in', ['flicker'], "Rule two. Lights OFF. I killed my flashlight, and stood very still."),
      ('s3', 'in', ['red'], "Paper dragged across the snow. Closer. Then it stopped, right BESIDE me."),
      ('s4', 'down', [], "Its coat was inches from my face. LOST DOG. LOST BOY."),
      ('s5', 'in', ['flicker'], "And one LOST GIRL. Yellow scarf. Red braids. Her name was CASS."),
      ('s6', 'in', ['red', 'shake'], "It bent down. I waited for its hand. But it never touched me. It just let one page FALL."),
      ('s7', 'in', [], "The streetlights came back on. It was gone. The page was still there, in the snow."),
      ('s8', 'in', ['red'], "The last poster was still BLANK. Except for the name at the bottom. MINE.")]
V6 = [('s1', 'in', ['red'], "The name on the poster was MINE."),
      ('s2', 'in', ['flicker'], "But I had another name. CASS. So I went down to the newspaper's archive."),
      ('s3', 'in', [], "Winter of ninety-six. The next box was January, nineteen ninety-SEVEN."),
      ('s4', 'in', [], "Front page. Papergirl, seventeen, MISSING. Last seen on Marrow Lane, on New Year's Eve."),
      ('s5', 'in', [], "She had my street. My age. My job. And TOMORROW was New Year's Eve."),
      ('s6', 'in', ['flicker'], "Then I saw what she was HOLDING."),
      ('s7', 'down', [], "The same stripes. The same collar. The same one white PAW."),
      ('s8', 'in', [], "I ran home. He was on my bed. WAITING."),
      ('s9', 'in', ['red'], "Biscuit is at least thirty years old. And he was never the one who was LOST.")]

if __name__ == '__main__':
    e5 = ep05(); e6 = ep06(e5)
    write('ep05', e5); write('ep06', e6)
    for n, V in ((5, V5), (6, V6)):
        d = {'format': 'short', 'voice': 'bm_george', 'speed': 0.92, 'title': f'Lost Cat — Part {n} 😨 #scarystories #horror', 'series': 'Lost Cat', 'episode': n, 'total': 12}
        if n % 2: d['next'] = 'TONIGHT'
        d['hook_svg'] = f'ep0{n}-hook.svg'
        d['scenes'] = [{'svg_file': f'ep0{n}-{k}.svg', 'move': m, 'fx': f, 'vo': v} for k, m, f, v in V]
        json.dump(d, open(os.path.join(HERE, f'ep0{n}.json'), 'w'), ensure_ascii=False, indent=1)
        print(n, sum(len(v.split()) for *_, v in V), 'words')
