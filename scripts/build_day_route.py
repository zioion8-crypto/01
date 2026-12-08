#!/usr/bin/env python3
"""Today's Seoul Route Builder (/tools/day-route/) — data builder + route check.

Writes tools/day-route/route-data.js: the 18 anchor areas, the subway graph over
the stations those areas touch, and a fallback copy of the 66 Seoul spots (the
page reads hub/data/spots.json first and falls back to this if the fetch fails).

Also prints every anchor-pair route the page will compute, so the numbers the
visitor sees can be checked against the real network.

Run:
  python3 scripts/build_day_route.py            # check table
  python3 scripts/build_day_route.py --write    # rebuild route-data.js
"""
import json, math, heapq, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# ---------------------------------------------------------------- anchors
# id -> (lat, lng, [(station, walk minutes)], emoji, names)
ANCHORS = [
    ('seoul-station', 37.5547, 126.9707, [('서울역', 3)], '🚉',
     ('Seoul Station', 'ソウル駅', '首爾站', '首尔站', 'Estación de Seúl')),
    ('namdaemun', 37.5592, 126.9776, [('회현', 5), ('서울역', 10)], '🏮',
     ('Namdaemun Market', '南大門市場', '南大門市場', '南大门市场', 'Mercado de Namdaemun')),
    ('myeongdong', 37.5636, 126.9845, [('명동', 2)], '💄',
     ('Myeongdong', '明洞', '明洞', '明洞', 'Myeongdong')),
    ('namsan', 37.5512, 126.9882, [('명동', 16)], '🗼',
     ('N Seoul Tower', 'Nソウルタワー', 'N首爾塔', 'N首尔塔', 'Torre N Seoul')),
    ('gyeongbokgung', 37.5796, 126.9770, [('경복궁', 3)], '🏯',
     ('Gyeongbokgung', '景福宮', '景福宮', '景福宫', 'Palacio Gyeongbokgung')),
    ('bukchon', 37.5826, 126.9830, [('안국', 9)], '🏘️',
     ('Bukchon Hanok Village', '北村韓屋村', '北村韓屋村', '北村韩屋村', 'Bukchon')),
    ('insadong', 37.5745, 126.9855, [('안국', 6)], '🍵',
     ('Insadong', '仁寺洞', '仁寺洞', '仁寺洞', 'Insadong')),
    ('gwangjang', 37.5700, 126.9997, [('종로5가', 4)], '🥘',
     ('Gwangjang Market', '広蔵市場', '廣藏市場', '广藏市场', 'Mercado de Gwangjang')),
    ('ikseondong', 37.5744, 126.9900, [('종로3가', 4)], '🌿',
     ('Ikseondong', '益善洞', '益善洞', '益善洞', 'Ikseondong')),
    ('hongdae', 37.5563, 126.9236, [('홍대입구', 2)], '🎸',
     ('Hongdae', '弘大', '弘大', '弘大', 'Hongdae')),
    ('yeonnam', 37.5623, 126.9250, [('홍대입구', 12)], '☕',
     ('Yeonnam-dong', '延南洞', '延南洞', '延南洞', 'Yeonnam')),
    ('seongsu', 37.5446, 127.0557, [('성수', 3)], '🏭',
     ('Seongsu', '聖水', '聖水', '圣水', 'Seongsu')),
    ('hannam', 37.5343, 127.0010, [('한남', 9)], '🖼️',
     ('Hannam', '漢南', '漢南', '汉南', 'Hannam')),
    ('itaewon', 37.5345, 126.9946, [('이태원', 2)], '🌍',
     ('Itaewon', '梨泰院', '梨泰院', '梨泰院', 'Itaewon')),
    ('gangnam', 37.4979, 127.0276, [('강남', 1)], '🛍️',
     ('Gangnam', '江南', '江南', '江南', 'Gangnam')),
    ('coex', 37.5115, 127.0595, [('삼성', 6)], '🐟',
     ('COEX', 'COEX', 'COEX', 'COEX', 'COEX')),
    ('jamsil', 37.5133, 127.1000, [('잠실', 2)], '🎡',
     ('Jamsil', '蚕室', '蠶室', '蚕室', 'Jamsil')),
    ('yeouido', 37.5219, 126.9245, [('여의도', 5)], '🌸',
     ('Yeouido', '汝矣島', '汝矣島', '汝矣岛', 'Yeouido')),
]
A = {a[0]: a for a in ANCHORS}

# stops each bus route calls at, from /tools/seoul-transit-map/ (checked 2026-12-08)
BUS = {
    '01A': ['myeongdong', 'namsan', 'namdaemun', 'gyeongbokgung', 'insadong'],
    '01B': ['myeongdong', 'namsan'],
    '402': ['seoul-station', 'namdaemun', 'namsan', 'itaewon', 'hannam', 'gangnam'],
    '405': ['seoul-station', 'namsan', 'itaewon'],
    '143': ['ikseondong', 'coex'],
    '401': ['seoul-station', 'myeongdong', 'coex'],
}

SHORT = {'seoul-station': ('Seoul Station', 'ソウル駅', '首爾站', '首尔站', 'Seúl'), 'namdaemun': ('Namdaemun', '南大門', '南大門', '南大门', 'Namdaemun'), 'myeongdong': ('Myeongdong', '明洞', '明洞', '明洞', 'Myeongdong'), 'namsan': ('Namsan', '南山', '南山', '南山', 'Namsan'), 'gyeongbokgung': ('Gyeongbokgung', '景福宮', '景福宮', '景福宫', 'Gyeongbokgung'), 'bukchon': ('Bukchon', '北村', '北村', '北村', 'Bukchon'), 'insadong': ('Insadong', '仁寺洞', '仁寺洞', '仁寺洞', 'Insadong'), 'gwangjang': ('Gwangjang', '広蔵市場', '廣藏市場', '广藏市场', 'Gwangjang'), 'ikseondong': ('Ikseondong', '益善洞', '益善洞', '益善洞', 'Ikseondong'), 'hongdae': ('Hongdae', '弘大', '弘大', '弘大', 'Hongdae'), 'yeonnam': ('Yeonnam', '延南', '延南', '延南', 'Yeonnam'), 'seongsu': ('Seongsu', '聖水', '聖水', '圣水', 'Seongsu'), 'hannam': ('Hannam', '漢南', '漢南', '汉南', 'Hannam'), 'itaewon': ('Itaewon', '梨泰院', '梨泰院', '梨泰院', 'Itaewon'), 'gangnam': ('Gangnam', '江南', '江南', '江南', 'Gangnam'), 'coex': ('COEX', 'COEX', 'COEX', 'COEX', 'COEX'), 'jamsil': ('Jamsil', '蚕室', '蠶室', '蚕室', 'Jamsil'), 'yeouido': ('Yeouido', '汝矣島', '汝矣島', '汝矣岛', 'Yeouido')}

# ---------------------------------------------------------------- subway
SEQ = {
    '1': ['서울역', '시청', '종각', '종로3가', '종로5가', '동대문', '동묘앞', '신설동', '제기동', '청량리', '회기'],
    '2': ['시청', '을지로입구', '을지로3가', '을지로4가', '동대문역사문화공원', '신당', '상왕십리',
          '왕십리', '한양대', '뚝섬', '성수', '건대입구', '구의', '강변', '잠실나루', '잠실',
          '잠실새내', '종합운동장', '삼성', '선릉', '역삼', '강남', '교대', '서초', '방배', '사당',
          '낙성대', '서울대입구', '봉천', '신림', '신대방', '구로디지털단지', '대림', '신도림',
          '문래', '영등포구청', '당산', '합정', '홍대입구', '신촌', '이대', '아현', '충정로'],
    '3': ['경복궁', '안국', '종로3가', '을지로3가', '충무로', '동대입구', '약수', '금호', '옥수',
          '압구정', '신사', '잠원', '고속터미널', '교대', '남부터미널', '양재', '매봉', '도곡',
          '대치', '학여울', '대청', '일원', '수서'],
    '4': ['혜화', '동대문', '동대문역사문화공원', '충무로', '명동', '회현', '서울역', '숙대입구',
          '삼각지', '신용산', '이촌', '동작', '이수', '사당'],
    '5': ['여의도', '여의나루', '마포', '공덕', '애오개', '충정로', '서대문', '광화문', '종로3가',
          '을지로4가', '동대문역사문화공원', '청구', '신금호', '행당', '왕십리', '마장', '답십리',
          '장한평', '군자', '아차산', '광나루', '천호'],
    '6': ['망원', '마포구청', '월드컵경기장', '디지털미디어시티', '합정', '상수', '광흥창', '대흥',
          '공덕', '효창공원앞', '삼각지', '녹사평', '이태원', '한강진', '버티고개', '약수', '청구',
          '신당', '동묘앞', '창신', '보문', '안암', '고려대', '월곡'],
    '9': ['당산', '국회의사당', '여의도', '샛강', '노량진', '노들', '흑석', '동작', '구반포',
          '신반포', '고속터미널', '사평', '신논현', '언주', '선정릉', '삼성중앙', '봉은사',
          '종합운동장', '삼전', '석촌고분', '석촌', '송파나루', '한성백제', '올림픽공원'],
    'A': ['서울역', '공덕', '홍대입구', '디지털미디어시티', '김포공항', '계양', '검암', '인천공항1터미널'],
    'B': ['왕십리', '서울숲', '압구정로데오', '강남구청', '선정릉', '선릉', '한티', '도곡',
          '구룡', '개포동', '대모산입구', '수서'],
}
# Gyeongui–Jungang branches at Hyochang Park, so it is an edge list
GJ = [('서울역', '효창공원앞'), ('효창공원앞', '용산'), ('효창공원앞', '공덕'),
      ('공덕', '서강대'), ('서강대', '홍대입구'), ('홍대입구', '가좌'), ('가좌', '디지털미디어시티'),
      ('용산', '이촌'), ('이촌', '서빙고'), ('서빙고', '한남'), ('한남', '옥수'), ('옥수', '응봉'),
      ('응봉', '왕십리'), ('왕십리', '청량리'), ('청량리', '회기')]

# minutes per stop, and the average wait for the next train
LMIN = {'1': 2.0, '2': 2.1, '3': 2.0, '4': 2.0, '5': 2.1, '6': 2.1, '9': 2.4, 'A': 3.3, 'B': 2.4, 'GJ': 2.6}
WAIT = {'1': 2.5, '2': 2.5, '3': 2.5, '4': 2.5, '5': 2.5, '6': 2.5, '9': 3, 'A': 6, 'B': 5, 'GJ': 6}
TRANSFER = 4.0

STN = {
    '서울역': 'Seoul Station', '시청': 'City Hall', '종각': 'Jonggak', '종로3가': 'Jongno 3-ga',
    '종로5가': 'Jongno 5-ga', '동대문': 'Dongdaemun', '동묘앞': 'Dongmyo', '신설동': 'Sinseol-dong',
    '제기동': 'Jegi-dong', '청량리': 'Cheongnyangni', '회기': 'Hoegi', '을지로입구': 'Euljiro 1-ga',
    '을지로3가': 'Euljiro 3-ga', '을지로4가': 'Euljiro 4-ga',
    '동대문역사문화공원': 'Dongdaemun History & Culture Park', '신당': 'Sindang',
    '상왕십리': 'Sangwangsimni', '왕십리': 'Wangsimni', '한양대': 'Hanyang Univ.',
    '뚝섬': 'Ttukseom', '성수': 'Seongsu', '건대입구': 'Konkuk Univ.', '구의': 'Guui',
    '강변': 'Gangbyeon', '잠실나루': 'Jamsillaru', '잠실': 'Jamsil', '잠실새내': 'Jamsil Saenae',
    '종합운동장': 'Sports Complex', '삼성': 'Samseong', '선릉': 'Seolleung', '역삼': 'Yeoksam',
    '강남': 'Gangnam', '교대': 'Seoul Nat’l Univ. of Education', '서초': 'Seocho',
    '방배': 'Bangbae', '사당': 'Sadang', '낙성대': 'Nakseongdae', '서울대입구': 'Seoul Nat’l Univ.',
    '봉천': 'Bongcheon', '신림': 'Sillim', '신대방': 'Sindaebang',
    '구로디지털단지': 'Guro Digital Complex', '대림': 'Daerim', '신도림': 'Sindorim',
    '문래': 'Mullae', '영등포구청': 'Yeongdeungpo-gu Office', '당산': 'Dangsan', '합정': 'Hapjeong',
    '홍대입구': 'Hongik Univ.', '신촌': 'Sinchon', '이대': 'Ewha Womans Univ.', '아현': 'Ahyeon',
    '충정로': 'Chungjeongno', '경복궁': 'Gyeongbokgung', '안국': 'Anguk', '충무로': 'Chungmuro',
    '동대입구': 'Dongguk Univ.', '약수': 'Yaksu', '금호': 'Geumho', '옥수': 'Oksu',
    '압구정': 'Apgujeong', '신사': 'Sinsa', '잠원': 'Jamwon', '고속터미널': 'Express Bus Terminal',
    '남부터미널': 'Nambu Bus Terminal', '양재': 'Yangjae', '매봉': 'Maebong', '도곡': 'Dogok',
    '대치': 'Daechi', '학여울': 'Hangnyeoul', '대청': 'Daecheong', '일원': 'Irwon', '수서': 'Suseo',
    '혜화': 'Hyehwa', '명동': 'Myeongdong', '회현': 'Hoehyeon',
    '숙대입구': 'Sookmyung Women’s Univ.', '삼각지': 'Samgakji', '신용산': 'Sinyongsan',
    '이촌': 'Ichon', '동작': 'Dongjak', '이수': 'Isu', '여의도': 'Yeouido', '여의나루': 'Yeouinaru',
    '마포': 'Mapo', '공덕': 'Gongdeok', '애오개': 'Aeogae', '서대문': 'Seodaemun',
    '광화문': 'Gwanghwamun', '청구': 'Cheonggu', '신금호': 'Singeumho', '행당': 'Haengdang',
    '마장': 'Majang', '답십리': 'Dapsimni', '장한평': 'Janghanpyeong', '군자': 'Gunja',
    '아차산': 'Achasan', '광나루': 'Gwangnaru', '천호': 'Cheonho', '망원': 'Mangwon',
    '마포구청': 'Mapo-gu Office', '월드컵경기장': 'World Cup Stadium',
    '디지털미디어시티': 'Digital Media City', '상수': 'Sangsu', '광흥창': 'Gwangheungchang',
    '대흥': 'Daeheung', '효창공원앞': 'Hyochang Park', '녹사평': 'Noksapyeong',
    '이태원': 'Itaewon', '한강진': 'Hangangjin', '버티고개': 'Beotigogae', '창신': 'Changsin',
    '보문': 'Bomun', '안암': 'Anam', '고려대': 'Korea Univ.', '월곡': 'Wolgok',
    '국회의사당': 'National Assembly', '샛강': 'Saetgang', '노량진': 'Noryangjin',
    '노들': 'Nodeul', '흑석': 'Heukseok', '구반포': 'Gubanpo', '신반포': 'Sinbanpo',
    '사평': 'Sapyeong', '신논현': 'Sinnonhyeon', '언주': 'Eonju', '선정릉': 'Seonjeongneung',
    '삼성중앙': 'Samseong Jungang', '봉은사': 'Bongeunsa', '삼전': 'Samjeon',
    '석촌고분': 'Seokchon Gobun', '석촌': 'Seokchon', '송파나루': 'Songpanaru',
    '한성백제': 'Hanseong Baekje', '올림픽공원': 'Olympic Park',
    '김포공항': 'Gimpo Int’l Airport', '계양': 'Gyeyang', '검암': 'Geomam',
    '인천공항1터미널': 'Incheon Int’l Airport T1', '서울숲': 'Seoul Forest',
    '압구정로데오': 'Apgujeong Rodeo', '강남구청': 'Gangnam-gu Office', '한티': 'Hanti',
    '구룡': 'Guryong', '개포동': 'Gaepo-dong', '대모산입구': 'Daemosan',
    '서강대': 'Sogang Univ.', '가좌': 'Gajwa', '용산': 'Yongsan', '서빙고': 'Seobinggo',
    '응봉': 'Eungbong',
}
LINE_COLOR = {'1': '#0052A4', '2': '#00A84D', '3': '#EF7C1C', '4': '#00A5DE', '5': '#996CAC',
              '6': '#CD7C2F', '9': '#8C7B62', 'A': '#1A6FB0', 'B': '#D99A00', 'GJ': '#4B9E86'}


def build_graph():
    adj = {}
    for ln, seq in SEQ.items():
        for a, b in zip(seq, seq[1:]):
            m = LMIN[ln]
            adj.setdefault(a, []).append((b, ln, m))
            adj.setdefault(b, []).append((a, ln, m))
    for a, b in GJ:
        adj.setdefault(a, []).append((b, 'GJ', LMIN['GJ']))
        adj.setdefault(b, []).append((a, 'GJ', LMIN['GJ']))
    return adj


def legs(adj, src, dst):
    pq = [(0.0, 0, src, '', [])]
    best = {}
    while pq:
        cost, n, st, ln, path = heapq.heappop(pq)
        key = (st, ln)
        if key in best:
            continue
        best[key] = cost
        if st == dst:
            out = []
            for line, a, b, m in path:
                if out and out[-1]['line'] == line:
                    out[-1]['to'] = b
                    out[-1]['stops'] += 1
                    out[-1]['min'] += m
                else:
                    out.append({'line': line, 'from': a, 'to': b, 'stops': 1, 'min': m})
            return {'total': cost, 'legs': out}
        for nxt, line, m in adj.get(st, []):
            nc = cost + m + (TRANSFER if (ln and line != ln) else 0)
            heapq.heappush(pq, (nc, n + 1, nxt, line, path + [(line, st, nxt, m)]))
    return None


def hav(p1, p2):
    R = 6371.0
    la1, lo1 = p1
    la2, lo2 = p2
    dphi = math.radians(la2 - la1)
    dlam = math.radians(lo2 - lo1)
    a = math.sin(dphi / 2) ** 2 + math.cos(math.radians(la1)) * math.cos(math.radians(la2)) * math.sin(dlam / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))


def walk_km(a, b):
    return hav(A[a][1:3], A[b][1:3]) * 1.28


def subway(adj, a, b):
    best = None
    for sa, wa in A[a][3]:
        for sb, wb in A[b][3]:
            r = legs(adj, sa, sb)
            if not r:
                continue
            ride = r['total'] + sum(WAIT[l['line']] for l in r['legs'])
            total = ride + wa + wb
            if best is None or total < best['total']:
                best = {'total': total, 'legs': r['legs'], 'access': wa + wb}
    return best


def busno(a, b):
    return [r for r, s in BUS.items() if a in s and b in s]


def main():
    adj = build_graph()
    ids = [a[0] for a in ANCHORS]
    rows = []
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            d = walk_km(a, b)
            s = subway(adj, a, b)
            bt = round(d / 0.22 + 6) if busno(a, b) else None
            rows.append((d, a, b, s, bt))
    rows.sort()
    for d, a, b, s, bt in rows:
        sub = ' + '.join(f"{l['line']}:{STN.get(l['from'], l['from'])}→{STN.get(l['to'], l['to'])}({l['stops']})"
                         for l in (s['legs'] if s else []))
        walk = round(d / 0.078)
        print(f"{a:14s} {b:14s} walk {walk:3d}m {d:4.1f}km | subway {round(s['total']) if s else '-':3d}m {sub}"
              + (f" | bus {'/'.join(busno(a, b))} ~{bt}m" if bt else ''))
    if '--write' in os.sys.argv:
        write(adj, ids)


def write(adj, ids):
    spots = json.load(open(os.path.join(ROOT, 'hub/data/spots.json'), encoding='utf-8'))['spots']
    keep = [s for s in spots if s['city'] == 'Seoul']
    lean = [{'n': s['no'], 'en': s['en'], 'cn': s['cn'], 'zh': s['zh'], 'ja': s['ja'],
             'kr': s['kr'], 'lat': s['lat'], 'lng': s['lng'], 'naver': s['naver'],
             'rain': 1 if s['rain'] else 0, 'cat': s['cat']} for s in keep]
    data = {
        'v': '2026-12-08b',
        'spotsVerified': json.load(open(os.path.join(ROOT, 'hub/data/spots.json'), encoding='utf-8'))['meta'].get('verifiedDate'),
        'anchors': [
            {'id': a[0], 'lat': a[1], 'lng': a[2], 'em': a[4],
             'st': [list(x) for x in a[3]], 'bus': [r for r, s in BUS.items() if a[0] in s],
             'n': dict(zip(('en', 'ja', 'tw', 'cn', 'es'), a[5])),
             's': dict(zip(('en', 'ja', 'tw', 'cn', 'es'), SHORT[a[0]]))}
            for a in ANCHORS],
        'lines': SEQ, 'gj': [list(e) for e in GJ], 'lmin': LMIN, 'wait': WAIT,
        'transfer': TRANSFER, 'lcol': LINE_COLOR, 'stn': STN, 'spots': lean,
    }
    out = os.path.join(ROOT, 'tools/day-route/route-data.js')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    body = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    with open(out, 'w', encoding='utf-8') as f:
        f.write("/* Today's Seoul Route Builder — data.\n"
                "   Generated by scripts/build_day_route.py on 2026-12-08 from hub/data/spots.json\n"
                "   (109 places, Seoul 66) and /tools/seoul-transit-map/ bus stops (checked 2026-12-08).\n"
                "   Do not hand-edit: rerun the script. */\n")
        f.write('window.KTB_ROUTE=' + body + ';\n')
    print('wrote', out, len(body), 'bytes')


if __name__ == '__main__':
    main()
