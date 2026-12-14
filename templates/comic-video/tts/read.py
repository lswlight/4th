"""../script.md → pieces.json: 장별 문장 줄마다 {ch, disp(화면 자막), read(읽는 말)}"""
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(D, '..', 'script.md')
DG = '영일이삼사오육칠팔구'
NAT = {1: '한', 2: '두', 3: '세', 4: '네', 5: '다섯', 6: '여섯', 7: '일곱', 8: '여덟', 9: '아홉', 10: '열', 11: '열한', 12: '열두'}
AGE_T = {4: '마흔', 5: '쉰'}


def sino4(n, one=False):  # 0~9999
    s = ''
    for v, u in ((1000, '천'), (100, '백'), (10, '십'), (1, '')):
        q = n // v % 10
        if q:
            s += ('' if (q == 1 and u and not one) else DG[q]) + u
    return s


def sino(n):
    if n == 0:
        return '영'
    eok, man, rest = n // 100000000, n // 10000 % 10000, n % 10000
    s = ''
    if eok: s += sino4(eok, one=True) + '억 '
    if man: s += ('' if man == 1 else sino4(man)) + '만 '
    if rest: s += sino4(rest)
    return s.strip()


def s1(n):
    return '일' if n == 1 else sino(n)


def num(x):
    return int(x.replace(',', ''))


def age(n):
    t, o = divmod(n, 10)
    return AGE_T[t] + (NAT[o] if o else '') + ' 살'


RULES = [
    (r'(\d+)\.(\d)%', lambda m: sino(num(m[1])) + '쩜' + DG[int(m[2])] + ' 프로'),   # 5.4% → 오쩜사 프로
    (r'(\d+)\.(\d)', lambda m: sino(num(m[1])) + '쩜' + DG[int(m[2])]),           # 1.5 / 3.3
    (r'(\d[\d,]*)만 (\d[\d,]*)천', lambda m: sino(num(m[1]) * 10000 + num(m[2]) * 1000).replace(' ', ' ')),
    (r'(\d[\d,]*)만 (\d[\d,]*)원', lambda m: sino(num(m[1]) * 10000 + num(m[2])) + ' 원'),
    (r'(\d[\d,]*)만', lambda m: sino(num(m[1]) * 10000).replace(' ', '')),
    (r'(\d)천', lambda m: sino(int(m[1]) * 1000)),
    (r'(\d)억', lambda m: sino4(int(m[1]), one=True) + '억'),
    (r'(\d+)세', lambda m: age(int(m[1]))),
    (r'(\d+)시(?!간)', lambda m: NAT[int(m[1])] + ' 시'),
    (r'(?<!\d)(\d)시간(?=[보은])', lambda m: NAT[int(m[1])] + ' 시간'),
    (r'(\d+)대 보험', lambda m: sino(int(m[1])) + '대 보험'),
    (r'(\d+)월', lambda m: {6: '유', 10: '시'}.get(int(m[1]), sino(int(m[1]))) + '월'),
    (r'(\d+)분의 (\d+)', lambda m: sino(int(m[1])) + '분의 ' + s1(int(m[2]))),
    (r'(\d+)cc', lambda m: sino(int(m[1])) + ' 씨씨'),
    (r'(\d+)%', lambda m: sino(int(m[1])) + ' 퍼센트'),
    (r'%', lambda m: ' 퍼센트'),
    (r'(\d+)층', lambda m: s1(int(m[1])) + ' 층'),
    (r'(\d+)평', lambda m: sino(int(m[1])) + ' 평'),
    (r'(\d+)일', lambda m: sino(int(m[1])) + ' 일'),
    (r'(\d+)미터', lambda m: sino(int(m[1])) + ' 미터'),
    (r'(\d+)기 ', lambda m: s1(int(m[1])) + '기 '),
    (r'(\d+)회', lambda m: sino(int(m[1])) + ' 회'),
    (r'(\d+)탄', lambda m: s1(int(m[1])) + ' 탄'),
    (r'(\d+)년', lambda m: s1(int(m[1])) + ' 년'),
    (r'(\d+)차', lambda m: s1(int(m[1])) + ' 차'),
    (r'(\d[\d,]*)(?=\s?[원도분주건톤대]|시간|킬로)', lambda m: sino(num(m[1])) + ' '),
    (r'(\d+)(?=로)', lambda m: s1(int(m[1]))),
]


BAD = []


def read(s):
    for pat, f in RULES:
        s = re.sub(pat, f, s)
    s = s.replace('·', ', ')
    s = re.sub(r' {2,}', ' ', s).replace(' ,', ',').replace(' .', '.')
    if re.search(r'\d', s): BAD.append(s)
    return s


def pieces():
    out, ch = [], None
    body = open(SRC).read().split('## 오프닝', 1)[1]
    for l in ('## 오프닝' + body).splitlines():
        l = l.strip()
        if l.startswith('## '):
            ch = l[3:].split(' ')[0].rstrip('.'); continue
        if not l or l.startswith(('(', '|', '※', '-')):
            continue
        out.append({'ch': ch, 'disp': l, 'read': read(l)})
    return out


# 녹음 점검 뒤 읽는 문장만 손본 것 (자막 disp 는 그대로)
FIX = {'6월의 어느 아침에는': ('유월의 어느 아침에는', '유월 어느 아침에는'), '900만 원대까지 올랐': ('구백만 원대', '구백만 원 대')}


if __name__ == '__main__':
    P = pieces()
    for p in P:
        for k, (a, b) in FIX.items():
            if k in p['disp']: p['read'] = p['read'].replace(a, b)
    json.dump(P, open(f'{D}/pieces.json', 'w'), ensure_ascii=False, indent=1)
    for i, p in enumerate(P):
        if re.search(r'\d', p['disp']):
            print(i, p['ch'], '|', p['read'])
    print(len(P), sum(len(p['read']) for p in P))
    print('남은 숫자:'); [print(' ', b) for b in BAD]
