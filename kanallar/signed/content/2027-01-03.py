#!/usr/bin/env python3
"""SIGNED 2027-01-03: 2 Short'un sahneleri + metinleri -> spec json.  usage: 2027-01-03.py <out dir>
Çizim yardımcıları 2027-01-02.py (ve onun üzerinden önceki günler) dosyasından gelir. Uzun video: 2027-01-03-long.py"""
import importlib.util, json, os, sys
sys.dont_write_bytecode = True
_s = importlib.util.spec_from_file_location('kit02', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-01-02.py'))
kit = importlib.util.module_from_spec(_s); _s.loader.exec_module(kit)
for _n in 'T R C L P G page shirt vest ball bball man STAND SIT goal stamp cal card bub Y W INK RED GRN SK SK2 arrow rays striker cheer ptag trophy bench agent city hooper yn paper contract cash lock DK DK2'.split(): globals()[_n] = getattr(kit, _n)

clock = kit.kit.clock
LV, LV2, LK = '#b3121f', '#25040a', '#d81e2e'     # Liverpool
BR, BR2 = '#3a4a6b', '#0c121f'
DN, DN2, DG = '#1b3a6b', '#07142a', '#ffc627'     # Nuggets
SA, SA2 = '#3c4250', '#0b0d12'                    # Spurs
KG, KG2 = '#4a2590', '#150a2e'                    # Kings
def squares(n, hot, x0, y0, per, s, gap, c1, c2): return ''.join(R(x0+(i % per)*(s+gap), y0+(i//per)*(s+gap), s, s, c1 if i in hot else c2, 14, INK, 5) for i in range(n))

S = {}
S['short1'] = [
 ("Liverpool's first signing of 2027 has played 103 MINUTES all season.", page(T(540, 340, 150, 'FIRST SIGNING OF 2027') + G(shirt(LK, Y, '', ''), 540, 420, 1.12) + T(540, 860, 300, '103', Y, stroke=INK) + T(540, 980, 110, 'MINUTES', W, mw=330) + stamp(540, 1110, 'ALL SEASON', Y, .8, -5), LV, LV2, 'rays'), 'in'),
 ("N'Guessan. French STRIKER. Eighteen.", page(T(540, 340, 150, "DJYLIAN N'GUESSAN") + striker(330, 880, .95, LK, LK, SK2, LK) + ball(600, 1120, 52) + card(790, 440, 330, 250, 'AGE', '18', Y) + card(790, 740, 330, 250, 'POSITION', 'NO. 9', Y), LV, LV2), 'out'),
 ("The deal was agreed in SEPTEMBER, for a reported 5 million euros.", page(T(540, 340, 150, 'AGREED IN SEPTEMBER') + contract(540, 430, 680, 600, 'LIVERPOOL', LK) + T(540, 830, 250, '€5M', INK, mw=560) + stamp(540, 1130, 'JOINS IN JANUARY', GRN, .95, -5), '#1f5f7a', '#06161f', 'diag'), 'in'),
 ("He's been on loan at BREST. The plan was all season.", page(T(540, 340, 150, 'THE LOAN PLAN') + city(260, 640, LK, 'LIVERPOOL') + arrow(425, 655, 640) + city(820, 640, '#c9ccd6', 'BREST') + T(820, 674, 100, 'BREST', INK, mw=240) + ''.join(R(122+i*142, 900, 126, 150, GRN, 16, INK, 6) + T(185+i*142, 1005, 84, m, INK, mw=110) for i, m in enumerate(('JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN'))) + T(540, 1180, 110, 'UNTIL SUMMER', Y), BR, BR2, 'diag'), 'out'),
 ("Four league games. ALL off the bench.", page(T(540, 340, 150, 'LIGUE 1 THIS SEASON') + card(315, 430, 390, 330, 'OFF THE BENCH', '4', Y) + card(765, 430, 390, 330, 'STARTS', '0', RED) + bench(130, 1040) + man(540, 1040, .8, '#c9ccd6', INK, SK2, *SIT), BR, BR2, 'pitch'), 'in'),
 ("He has never scored a senior LEAGUE goal. So why now?", page(T(540, 340, 150, 'SENIOR LEAGUE GOALS') + goal(150, 440, 780, 520) + T(540, 870, 480, '0', Y, stroke=INK) + ball(540, 1130, 80), '#187a55', '#04201a'), 'out'),
 ("Hugo EKITIKE ruptured his Achilles in April. He's still out.", page(T(540, 340, 150, 'HUGO EKITIKE') + G(shirt('#6b7284', W, 'EKITIKE', ''), 350, 450, .74) + C(350, 760, 80, RED, W, 10) + R(333, 709, 34, 102, W, 6) + R(299, 743, 102, 34, W, 6) + cal(800, 640, .7, 'SINCE', 'APR') + T(800, 930, 120, 'ACHILLES', RED, mw=360) + R(150, 1060, 780, 130, '#10141f', 30, W, 7) + T(540, 1160, 96, 'LATE JANUARY AT THE EARLIEST', W, mw=720), LV, LV2, 'diag'), 'in'),
 ("That leaves one senior number nine. ISAK.", page(T(540, 340, 150, 'ONE SENIOR NO. 9') + G(shirt(LK, Y, 'ISAK', '9'), 540, 430, 1.05) + T(540, 1200, 120, 'AND NOBODY BEHIND HIM?'), LV, LV2, 'rays'), 'out'),
 ("So The Athletic reports Liverpool are set to CUT the loan short.", page(T(540, 340, 150, 'CHANGE OF PLAN') + city(260, 640, '#8d93a5', 'BREST') + arrow(425, 655, 640, GRN) + city(820, 640, LK, 'LIVERPOOL') + paper(540, 1000, 760, 380, 'LOAN: CUT SHORT', 'REPORTED, NOT OFFICIAL', -2), '#1f5f7a', '#06161f', 'diag'), 'in'),
 ("Reported arrival? January FIFTH. Under-21s first. First team if NEEDED.", page(T(540, 340, 150, 'REPORTED ARRIVAL') + cal(300, 720, .85, 'JAN', '5') + R(560, 520, 400, 190, '#aeb8cc', 24, INK, 8) + T(760, 650, 120, 'UNDER-21S', INK, mw=350) + P('M730 730 h60 v60 h50 l-80 80 l-80 -80 h50z', Y) + R(560, 890, 400, 190, LK, 24, W, 8) + T(760, 1020, 120, 'FIRST TEAM?', W, mw=350), LV, LV2, 'rays'), 'out'),
 ("Smart cover? Or buy a REAL striker?", page(T(540, 340, 170, 'YOUR VERDICT', Y) + G(shirt(LK, Y, "N'GUESSAN", '?'), 540, 420, .98) + yn('SMART', 'BUY ONE', GRN, '#10141f'), LV, LV2, 'rays'), 'in'),
]
S['short2'] = [
 ("Almost 27 THOUSAND career points. And right now, no team.", page(T(540, 340, 150, 'CAREER POINTS') + T(540, 620, 300, '26,965', Y) + G(vest('#6b7284', W, '', ''), 540, 700, .72) + T(540, 1010, 200, '?', W) + stamp(540, 1190, 'NO TEAM', RED, .85, -5), DK, DK2, 'rays'), 'in'),
 ("DeMar DEROZAN. Last month, he passed Hakeem Olajuwon.", page(T(540, 340, 150, 'ALL-TIME SCORING') + ''.join(R(120, 430+i*190, w, 160, c, 22, INK, 7) + T(160, 430+i*190+112, 100, n, k, 'start', 480) + T(90+w, 430+i*190+112, 100, v, k, 'end', 230) for i, (n, v, w, c, k) in enumerate((('DEROZAN', '26,965', 840, DG, INK), ('OLAJUWON', '26,946', 815, '#8893ab', INK), ('DUNCAN', '26,496', 780, '#5a6684', W)))) + bball(540, 1120, 90), DN, DN2, 'court'), 'out'),
 ("December 23rd. Denver play the LAKERS.", page(T(540, 340, 150, 'DENVER V LAKERS') + cal(540, 700, 1.05, 'DECEMBER', '23') + G(vest(DN, DG, 'DENVER', ''), 270, 960, .42) + T(540, 1140, 130, 'VS', W) + G(vest('#4b2380', Y, 'LAKERS', ''), 810, 960, .42), DN, DN2, 'diag'), 'in'),
 ("He plays SIX minutes. Zero points.", page(T(540, 340, 150, 'HIS NIGHT') + clock(540, 690, 260, .125, RED) + card(315, 1000, 390, 230, 'MINUTES', '6', Y) + card(765, 1000, 390, 230, 'POINTS', '0', RED), DK, DK2, 'rays'), 'out'),
 ("Reportedly, he took HIMSELF out, frustrated with his role.", page(T(540, 340, 150, 'HE PULLED HIMSELF?') + R(650, 440, 300, 790, '#0a0d16', 10, W, 12) + R(690, 480, 220, 70, GRN, 10) + T(800, 538, 70, 'EXIT', INK) + man(370, 900, 1.0, DN, DN, SK2, [((-120, -120), (-150, -10)), ((125, -120), (150, -10))], [((-60, 125), (-120, 245)), ((70, 115), (130, 240))], sock=W) + arrow(480, 690, 900, Y, 20), DN, DN2, 'court'), 'in'),
 ("Five days later, he's cut. He reportedly gave up the REST of his salary.", page(T(540, 340, 150, 'WAIVED: DECEMBER 28') + G(vest(DN, DG, 'DEROZAN', ''), 320, 470, .8) + P('M170 560 L210 520 L480 930 L440 970z', RED, W, 7) + P('M470 560 L430 520 L160 930 L200 970z', RED, W, 7) + cash(780, 600, .95, -8) + cash(780, 730, .95, 6) + cash(780, 860, .95, -4) + L([(620, 920), (940, 520)], RED, 28) + T(540, 1160, 120, 'GAVE UP HIS REMAINING PAY', Y), '#5a1530', '#17060d', 'diag'), 'out'),
 ("Now, 29 teams can sign him. One is NOT allowed.", page(T(540, 340, 150, '30 NBA TEAMS') + squares(30, {22}, 130, 430, 6, 122, 18, RED, GRN) + T(191+4*140, 430+3*140+92, 110, 'X', W), DK, DK2, 'rays'), 'in'),
 ("SACRAMENTO. They cut him last summer. They're locked out until July.", page(T(540, 340, 150, 'SACRAMENTO KINGS') + G(vest(KG, '#c9ccd6', 'KINGS', ''), 320, 470, .8) + lock(770, 680, 1.0) + R(130, 1040, 820, 160, RED, 30, W, 8) + T(540, 1155, 110, 'NOT UNTIL JULY 1, 2027', W, mw=760), KG, KG2, 'diag'), 'out'),
 ("Insider Chris Haynes named Miami. And SAN ANTONIO.", page(T(540, 340, 150, 'REPORTED OPTIONS') + city(290, 640, '#9c1238', 'MIAMI') + city(790, 640, '#10141f', 'SAN', 'ANTONIO') + G(vest('#6b7284', W, 'DEROZAN', '?'), 540, 820, .6), '#1f5f7a', '#06161f', 'court'), 'in'),
 ("The Spurs are 30 and 6. BEST in the league.", page(T(540, 340, 150, 'SAN ANTONIO SPURS') + T(540, 690, 360, '30-6', Y) + squares(36, set(range(30)), 133, 760, 9, 76, 16, GRN, RED) + T(540, 1228, 76, 'THROUGH DECEMBER 31'), SA, SA2, 'rays'), 'out'),
 ("Eighteen seasons. ZERO rings.", page(T(540, 340, 150, 'SEASONS: 18') + '<ellipse cx="540" cy="850" rx="210" ry="225" fill="none" stroke="#8893ab" stroke-width="54"/>' + P('M430 560 L480 470 H600 L650 560 L540 660z', '#dfe5f0', INK, 10) + L([(430, 560), (650, 560)], INK, 8) + T(540, 930, 260, '0', Y) + T(540, 1200, 130, 'CHAMPIONSHIPS: ZERO'), DK, DK2, 'diag'), 'in'),
 ("So which team should give him one LAST shot?", page(T(540, 340, 170, 'NAME THE TEAM', Y) + G(vest('#2a5fb8', Y, 'DEROZAN', '?'), 400, 440, .95) + bball(810, 640, 120) + R(120, 1080, 840, 150, W, 75, INK, 8) + T(190, 1190, 105, 'YOUR TEAM HERE...', '#8893ab', 'start', 700), DN, DN2, 'rays'), 'in'),
]
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, sc in S.items():
        json.dump({'format': 'short', 'style': 'clean', 'accent': '#ffd23f', 'voice': 'am_michael', 'speed': 1.03,
                   'scenes': [{'svg': s, 'vo': v, 'move': m} for v, s, m in sc]}, open(f'{out}/{k}.json', 'w'), ensure_ascii=False)
        for i, (v, s, m) in enumerate(sc): open(f'{out}/{k}_{i:02d}.svg', 'w').write(s)
