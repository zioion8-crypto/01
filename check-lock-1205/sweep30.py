import re, glob, os

FILES = []
for pat in ('**/*.html', '**/*.txt', '**/*.js'):
    FILES.extend(glob.glob(pat, recursive=True))
FILES = [f for f in FILES if not f.startswith('01/') and '/node_modules/' not in f]

# phrase-level replacements applied wherever they appear
RULES = [
    # English
    ('Free 30-spot map (A4)', 'Free preview map (A4)'),
    ('Free: 30-pin Seoul map', 'Free: preview map (18 places)'),
    ('The 30-pin map and the one-page sheet cost nothing.',
     'The preview map and the one-page sheet cost nothing.'),
    ('$0 Free Seoul 30-Pin Map', '$0 Free Preview Map'),
    ('KML for Google Maps · 30 pins · no sign-up', '18 places, one per area · no sign-up'),
    ('Also free: the 30-pin Seoul map', 'Also free: the preview map (18 places)'),
    ('the free 30-pin Seoul sample is right here.', 'the 18 free previews are right here.'),
    ('Free Seoul 30-pin map', 'Free preview map'),
    # Japanese
    ('無料30スポット地図（A4）', '無料プレビューマップ（A4）'),
    ('こちらも無料：ソウル30ピン地図', 'こちらも無料：プレビューマップ（18か所）'),
    ('無料のソウル30ピン見本からどうぞ。', '無料の18か所からどうぞ。'),
    # Chinese (traditional)
    ('免費 30 個地點地圖（A4）', '免費預覽地圖（A4）'),
    ('免費30個地點地圖（A4）', '免費預覽地圖（A4）'),
    ('免費 30 處地圖', '免費預覽地圖（18 處）'),
    ('同樣免費：首爾 30 處地圖', '同樣免費：免費預覽地圖（18 處）'),
    ('免費的首爾 30 點樣本在這裡。', '免費的 18 處在這裡。'),
    # Chinese (simplified)
    ('免费 30 个地点地图（A4）', '免费预览地图（A4）'),
    ('免费30个地点地图（A4）', '免费预览地图（A4）'),
    ('同样免费：首尔 30 处地图', '同样免费：免费预览地图（18 处）'),
    ('首尔 30 处 KML', '18 处免费预览'),
    ('首尔 30 处先看的地图页', '首尔 18 处免费预览的地图页'),
    ('先看免费的 30 处地图', '先看免费的 18 处预览'),
    # Spanish
    ('Mapa gratis de 30 sitios (A4)', 'Mapa de vista previa (A4)'),
    ('Mapa gratis de 30 lugares (A4)', 'Mapa de vista previa (A4)'),
    ('El mapa de 30 pines y la hoja de una página son gratis.',
     'El mapa de vista previa y la hoja de una página son gratis.'),
    ('$0 Mapa gratis de Seúl con 30 pines', '$0 Mapa de vista previa'),
    ('KML para Google Maps · 30 pines · sin registro', '18 lugares, uno por zona · sin registro'),
    ('Gratis: mapa de Seúl con 30 pines', 'Gratis: mapa de vista previa (18 lugares)'),
    ('la muestra gratuita de 30 puntos de Seúl está aquí.', 'los 18 gratuitos, uno por zona, están aquí.'),
    # llms.txt
    ('The free 30-pin Seoul map is at', 'The free preview map is at'),
    # lang.js no-JS fallbacks (zh / cn)
    ('同樣的地點在免費30點地圖樣本裡', '同樣的地點在免費預覽的18處裡'),
    ('同样的地点在免费30点地图样本里', '同样的地点在免费预览的 18 处里'),
]

changed = {}
for f in FILES:
    try:
        s = open(f, encoding='utf-8').read()
    except UnicodeDecodeError:
        continue
    o = s
    for a, b in RULES:
        if a in s:
            changed.setdefault(os.path.basename(f), []).append((a, s.count(a)))
            s = s.replace(a, b)
    if s != o:
        open(f, 'w', encoding='utf-8').write(s)

for k, v in sorted(changed.items()):
    print(k, v)
print('files changed', len(changed))
