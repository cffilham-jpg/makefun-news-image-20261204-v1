"""Deterministic, flat-shape news illustration; facts supplied in the brief."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
W = 1024
BG = '#f3efe4'
INK = '#17282c'
TEAL = '#126363'
RUST = '#a4422d'
AMBER = '#efba59'
MUTED = '#536363'
FONT = '/usr/share/fonts/truetype/dejavu/'
im = Image.new('RGB', (W, W), BG)
d = ImageDraw.Draw(im)


def font(size, bold=False):
    return ImageFont.truetype(FONT + ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'), size)


def line(text, x, y, width, size, color=INK, bold=False):
    f = font(size, bold)
    assert d.textlength(text, font=f) <= width, (text, width, size)
    d.text((x, y), text, fill=color, font=f, anchor='lt')


def paragraph(text, x, y, width, size, max_lines, color=INK, bold=False, leading=None):
    f = font(size, bold)
    lines = []
    for word in text.split():
        candidate = (lines[-1] + ' ' + word) if lines else word
        if lines and d.textlength(candidate, font=f) <= width:
            lines[-1] = candidate
        else:
            assert d.textlength(word, font=f) <= width, word
            lines.append(word)
    assert len(lines) <= max_lines, (text, lines, max_lines)
    step = leading or size + 3
    for i, value in enumerate(lines):
        line(value, x, y + i * step, width, size, color, bold)
    return len(lines) * step


def tag(text, x, y, color=TEAL):
    width = int(d.textlength(text, font=font(10, True)) + 1) + 12
    d.rectangle((x, y, x + width, y + 15), fill=color)
    line(text, x + 6, y + 3, width - 12, 10, BG, True)


def icon(kind, x, y, color):
    if kind == 'ship':
        d.polygon([(x, y+7), (x+22, y+7), (x+17, y+15), (x+5, y+15)], fill=color)
        d.rectangle((x+7, y, x+15, y+7), fill=color)
    elif kind == 'train':
        d.rectangle((x+2, y, x+20, y+12), outline=color, width=2)
        d.line((x, y+17, x+23, y+17), fill=color, width=2)
        for a in (6, 16):
            d.ellipse((x+a-2,y+11,x+a+2,y+15), fill=color)
    elif kind == 'heat':
        d.ellipse((x+4,y+3,x+18,y+17), outline=color,width=2)
        d.line((x+11,y-1,x+11,y+21),fill=color,width=2)
        d.line((x,y+10,x+23,y+10),fill=color,width=2)
    elif kind == 'chart':
        d.line((x,y,x,y+17,x+24,y+17),fill=color,width=2)
        d.line((x+3,y+3,x+11,y+6,x+16,y+4,x+22,y+13),fill=color,width=3)
    elif kind == 'ticket':
        d.polygon([(x,y),(x+17,y),(x+24,y+9),(x+17,y+18),(x,y+18)],outline=color,width=2)
        d.ellipse((x+15,y+6,x+19,y+10),fill=color)
    elif kind == 'missile':
        d.polygon([(x,y+18),(x+7,y+3),(x+23,y),(x+16,y+15)], fill=color)
    elif kind == 'return':
        d.line((x+22,y+3,x+6,y+3,x+6,y+17),fill=color,width=3)
        d.polygon([(x,y+10),(x+6,y+18),(x+12,y+10)],fill=color)
    else:
        d.rectangle((x+3,y+2,x+21,y+5),fill=color)
        d.rectangle((x,y+16,x+24,y+19),fill=color)
        for a in (4,11,18):
            d.rectangle((x+a,y+6,x+a+2,y+15),fill=color)


# Header: the date is the board's masthead.
d.rectangle((0,0,1024,100),fill=INK)
line('THE WORLD IN ONE DAY · 21 DATED STORIES · 6 CONTINENTS',24,12,976,15,AMBER,True)
line('Friday 4 December 2026',20,33,984,53,AMBER,True)
line('KYIV MOURNS 13  /  PAPUA UNREST  /  INDIA RAISES RATES',24,85,976,12,BG,True)

tickers = [('13','Kyiv mourning'),('62','Papua dead'),('6.00%','India repo'),('-6,000','US payrolls'),('41.7C','Sydney Airport'),('5.5-3.5','Sindarov leads')]
d.rectangle((0,100,1024,150),fill=TEAL)
for i,(number,label) in enumerate(tickers):
    x = i * 170 + 12
    if i:
        d.line((x-8,108,x-8,142),fill='#65a09a')
    line(number,x,104,158,25,BG,True)
    line(label,x,134,158,11,BG)

# Lead panel; the image is drawn entirely with primitive shapes.
line('01 / EUROPE',20,160,550,11,TEAL,True)
line('Kyiv',18,178,560,72,INK,True)
line('mourns 13',18,252,560,72,INK,True)
paragraph('13 civilians killed in Russian attacks, 2–3 Dec. Homes and Obolon mall hit; 4 died there. Entertainment banned; city flags at half-mast.',21,331,345,13,4,leading=15)
line('Source: Mayor Vitali Klitschko',21,395,330,11,MUTED)
tag('CONFIRMED',21,412)
# Skyline at the lower right of the lead, with candles and half-mast flag.
for x,h in [(393,29),(417,44),(443,32),(468,56),(496,36),(523,47),(550,29)]:
    d.rectangle((x,375-h,x+19,375),fill=TEAL)
    for yy in range(375-h+7,370,10):
        d.rectangle((x+6,yy,x+9,yy+3),fill=BG)
d.line((548,310,548,374),fill=INK,width=2)
d.rectangle((550,330,577,338),fill=TEAL)
d.rectangle((550,339,577,347),fill=AMBER)
for x,h in [(401,23),(431,30),(461,20)]:
    d.rectangle((x,407-h,x+9,407),fill=AMBER)
    d.polygon([(x+4,397-h),(x,404-h),(x+8,404-h)],fill=RUST)
line('ILLUSTRATION',487,402,110,9,MUTED)
d.line((600,160,600,415),fill='#c6cdc4',width=1)

line('02 / ASIA',618,160,385,11,RUST,True)
line('Papua: 62 dead',615,181,390,42,INK,True)
paragraph('Police: 39 dead in Wamena; about 69 injured and 11,111 displaced.',618,231,380,14,2)
paragraph('Unrest followed a 1 Dec dormitory attack in Kendari and false reports of 18 student deaths.',618,268,380,12,2)
line('Source: Indonesian national police · 4 Dec',618,301,380,10,MUTED)
tag('OFFICIAL',921,300,RUST)
d.line((618,321,1004,321),fill='#c6cdc4')
line('03 / ASIA',618,332,380,11,TEAL,True)
line('India: 6.00%',615,349,390,43,INK,True)
line('Repo +0.50 points; inflation above 6% ceiling.',618,397,380,13)
line('Source: India central bank · from 5.50%',618,417,300,10,MUTED)
tag('OFFICIAL',921,415)

cards = [
    ('04 / W. ASIA', ['Iran claims','tankers hit','mines'], 'Guards say 3 tankers hit mines and burned in Hormuz since Thu night; 2 turned back. Unnamed ships; Reuters cannot verify. Strait carries ~1/5 of world oil.', 'Reuters / Revolutionary Guards', 'CLAIM', 'ship'),
    ('05 / E. ASIA', ['Kim returns','home by','train'], 'Kim crossed into N. Korea at dawn Friday on his private train after his first China state visit: Xi talks and a Tianjin tour.', 'State visit account', 'CONFIRMED', 'train'),
    ('06 / N. AMERICA', ['US jobs fall','by 6,000'], 'US November payrolls fell 6,000 vs about +90,000 forecast. Unemployment: 4.0%. Reported Friday.', 'US Bureau of Labor Statistics', 'OFFICIAL', 'chart'),
    ('07 / EUROPE', ['Italy strike','halts travel'], 'Friday’s 24-hour grassroots union general strike halted trains and hit flights, motorways and local transport.', 'Friday transport reports', 'TODAY', 'train'),
    ('08 / OCEANIA', ['Sydney','bakes at','41.7C'], 'Airport heat on Friday in summer’s first major heatwave. Total fire bans across much of NSW and Victoria.', 'Friday weather reports', 'CONFIRMED', 'heat'),
    ('09 / OCEANIA', ['Court finds','discounts','illusory'], 'Federal Court: all 12 sample Woolworths Prices Dropped tickets misled. Higher “was” prices held too briefly; discounts illusory.', 'Australia Federal Court', 'OFFICIAL', 'ticket'),
    ('10 / W. ASIA', ['Missile','downed over','Riyadh'], 'Saudi-led coalition says it intercepted and destroyed a Houthi cruise missile toward Riyadh on 4 Dec, the second night running.', 'Saudi-led coalition', 'OFFICIAL', 'missile'),
    ('11 / SE. ASIA', ['Sara Duterte','takes stand'], 'Sara Duterte, defence’s last witness on impeachment Day 49, called the trial politicised and denied unexplained wealth.', 'Friday trial testimony', 'TODAY', 'court'),
    ('12 / S. AMERICA', ['Gonzalez','ends exile'], 'Edmundo Gonzalez returned to Caracas after 27 months in Spain. Left Sept 2024 under arrest warrant after disputed election.', 'Friday return reports', 'CONFIRMED', 'return'),
    ('13 / N. AMERICA', ['Bolton','jailed','6 months'], 'Maryland federal judge: 6 months, $2.25m fine for retaining national-defence information. Former US security adviser pleaded guilty.', 'Maryland federal court', 'OFFICIAL', 'court'),
]
for i,(region,heads,body,source,status,shape) in enumerate(cards):
    col,row = i%5,i//5
    x,y = 16+col*200,443+row*185
    color = RUST if status=='CLAIM' else TEAL
    d.rectangle((x,y,x+191,y+177),fill='#e8e9df' if row==0 else '#e6e6db')
    d.rectangle((x,y,x+191,y+3),fill=color)
    line(region,x+8,y+11,175,10,color,True)
    icon(shape,x+160,y+4,color)
    headline_size = 28
    while any(d.textlength(headline, font=font(headline_size, True)) > 181 for headline in heads):
        headline_size -= 1
    assert headline_size >= 24
    assert len(heads) <= 3
    for j,headline in enumerate(heads):
        assert 24+j*27+font(headline_size, True).getbbox(headline, anchor='lt')[3] < 106
        line(headline,x+7,y+24+j*27,181,headline_size,INK,True)
    # Increase supporting type only when the unchanged wording fits above its source.
    summary_size = 10
    summary_words = body.split()
    summary_lines = ['']
    for word in summary_words:
        candidate = (summary_lines[-1] + ' ' + word).strip()
        if d.textlength(candidate, font=font(summary_size)) <= 175:
            summary_lines[-1] = candidate
        else:
            summary_lines.append(word)
    if len(summary_lines) * 11 > 50:
        summary_size = 9
    height = paragraph(body,x+8,y+119,175,summary_size,5,leading=summary_size+1)
    assert 119+height <= 169
    line(source,x+8,y+169,175,8,MUTED)
    # Status is placed beside the region, using a short, clear textual label.
    line(status,x+8,y+106,175,9,color,True)

# Dotted map: schematic continental silhouettes with thirteen story pins.
d.rectangle((0,816,1024,947),fill=INK)
line('13 SIGNALS / 6 CONTINENTS',18,826,335,13,AMBER,True)
land = [ [(23,36),(80,29),(117,48),(93,75),(53,68)], [(98,78),(127,87),(137,114),(116,128),(105,104)], [(162,38),(197,29),(219,44),(200,59)], [(185,63),(217,64),(232,91),(212,117),(195,94)], [(218,31),(287,25),(328,52),(293,76),(238,65)], [(285,102),(320,98),(335,116),(300,123)] ]
def inside(px,py,poly):
    hit=False
    j=len(poly)-1
    for k,(ax,ay) in enumerate(poly):
        bx,by=poly[j]
        if (ay>py)!=(by>py) and px<(bx-ax)*(py-ay)/(by-ay)+ax:
            hit=not hit
        j=k
    return hit
for xx in range(20,345,7):
    for yy in range(22,125,7):
        if any(inside(xx,yy,p) for p in land):
            d.ellipse((xx,yy+816,xx+2,yy+818),fill='#668382')
pins=[(206,43),(308,81),(264,66),(231,58),(304,43),(71,49),(188,43),(326,113),(294,112),(240,77),(314,66),(107,92),(49,47)]
for n,(px,py) in enumerate(pins,1):
    yy=py+816
    d.ellipse((px-8,yy-8,px+8,yy+8),fill=AMBER)
    label=str(n)
    fw=d.textlength(label,font=font(9,True))
    line(label,px-fw/2,yy-4,16,9,INK,True)
line('ALSO ON FRIDAY 4 DECEMBER',374,825,630,16,AMBER,True)
briefs = [
    'Kospi ~−5%: OpenAI revenue report ~20% below internal goal revives AI fears.',
    'Seoul appeal cuts Yoon’s drone-case prison sentence from 30 years to 23.',
    'Chess Game 9 drawn; Sindarov leads Gukesh 5.5–3.5 in Geneva.',
    'Montevideo Mercosur summit: Milei takes rotating chair amid feud with Lula.',
    'Kampala: requiem Mass and free tribute concert for Jose Chameleone.',
    'Study: Europe’s 2026 summer extremes cost €112bn in lost output.',
    'ICC Duterte trial Day 5 in The Hague after Maria Ressa was discharged.',
    'Hanukkah’s first candle is lit at sundown Friday.',
]
for i,value in enumerate(briefs):
    line(value,374,849+i*11.5,630,11,BG)

d.rectangle((0,947,1024,1024),fill='#dfdfd2')
line('DATE CHECK — not 4 December, so left out:',17,954,990,13,RUST,True)
paragraph('Senegal Bargny boat: capsized ~1 Dec (toll reported 2–3 Dec); Darfur aid-house drone strike: overnight 2–3 Dec; England flu figures: 3 Dec; Huang Senate hearing: 3 Dec; Bitcoin plunge: 3 Dec.',17,973,990,12,2,leading=15)
line('Scenes are illustrations. CONFIRMED: reported event. OFFICIAL: authority’s account. CLAIM: unverified assertion.',17,1008,990,11,INK)

output = ROOT / 'entry.png'
im.save(output, optimize=True)
assert im.size == (1024,1024)
assert output.stat().st_size <= 1048576
print(f'Rendered {output.name}: {output.stat().st_size:,} bytes; all text widths asserted.')
