"""3탄(무인매장 1년, 39세 과장) 그림 컷 목록. python3 cuts.py → prompts.json, prompts.md (예시: 3탄 무인매장 컷 49장)
화풍은 2탄과 같고, 주인공 얼굴은 2탄 민석(무테안경·흰머리·배 나온 체형)과 겹치지 않게 정했다."""
import json
STYLE = ("Korean webtoon comic art style, clean confident ink linework, cel-shaded coloring with soft gradients, "
         "one single full-frame cinematic illustration of a single moment, set in Gunpo and Anyang, Gyeonggi-do, South Korea. "
         "No text, no letters, no readable signs, no numbers, no speech bubbles, no watermark.")
J = ("Jihoon: ordinary-looking Korean office worker in his late 30s (39), not handsome, plain everyday face like a typical young dad, "
     "slightly round face with soft cheeks, small single-lidded eyes with light under-eye shadows from fatigue, smooth skin with no deep wrinkles, "
     "a slightly flat nose, short neat full black hair with a plain side part, average slim build with slightly rounded shoulders, "
     "clean-shaven with a faint shadow, no glasses, drawn in a grounded realistic webtoon style rather than an idealized pretty-boy style")
WORK = "wearing a navy zip-up company work jumper over a light gray collared shirt and dark work trousers, no logos"
APRON = "wearing a dark green canvas apron over a gray hoodie and jeans"
HOME = "wearing a plain charcoal T-shirt and gray sweatpants"
FAM = "his wife: late-30s Korean woman with a low ponytail and a cardigan; their 7-year-old daughter with a short bob haircut"
STORE = ("the store: a small 15-pyeong Korean unmanned self-service shop with a white and light-wood interior, a self-order kiosk "
         "by the glass door, an automatic coffee machine and ice maker corner on the left wall, a row of six glass-door freezers full of "
         "ice cream, snack shelves on the right, bright white lighting, glass storefront on the ground floor of an older apartment complex shopping arcade")
MIN = ("cameo of Minseok from the previous episode: 43-year-old Korean man with thin rimless glasses and a few gray strands, "
       "wearing a charcoal riding jacket with reflective stripes, holding a matte gray full-face helmet")
KR = "Korean-style streets, apartments and storefronts; Korean taxis are orange or white."
# (번호, 장, 한글 설명, 코드: W=작업점퍼 A=앞치마 H=집옷 F=가족 S=매장 M=민석 카메오 -=인물 없음, 장면)
CUTS = [
 ('C1', '인물', '지훈 캐릭터 시트: 작업 점퍼와 앞치마 두 벌', 'WA', 'character reference sheet of Jihoon: front view and three-quarter view, left full-body in the work jumper, right full-body in the apron holding a box of snacks, neutral gray background'),
 ('C2', '인물', '가족 캐릭터 시트: 아내와 일곱 살 딸', 'F', 'character reference sheet of Jihoon\'s wife and daughter standing together, casual home clothes, neutral gray background'),
 ('C3', '배경', '매장 기준 그림: 밤에 본 매장 안팎', 'S', 'establishing view of the store at night from the alley, warm glowing glass storefront, interior clearly visible, no people'),
 ('01', '오프닝', '불 켜진 무인 가게들이 늘어선 밤 골목', '-', 'a residential alley at night lined with several brightly lit unmanned shops, ice cream shop, cafe, meal kit store, no staff inside, a few passersby'),
 ('02', '오프닝', '매장 유리문 앞에서 안을 들여다보는 지훈', 'WS', 'Jihoon standing in front of the glowing glass door of the store at night looking inside, reflection of his face on the glass, thoughtful'),
 ('03', '오프닝', '군포 공장 사무동, 생산관리팀의 지훈', 'W', 'Jihoon holding a tablet on a factory floor walkway overlooking production lines in Anyang, safety signs without text, colleagues in the background'),
 ('04', '오프닝', '거실에서 그림 그리는 딸을 바라보는 지훈', 'HF', 'evening in a modest Gunpo apartment, Jihoon sitting on the floor watching his daughter draw with crayons at a low table, gentle but worried face'),
 ('05', '오프닝', '밤 책상, 적금 통장과 계산기', 'H', 'Jihoon at a desk at night with a savings passbook, a calculator and a phone banking app, desk lamp light, nothing readable'),
 ('06', '오프닝', '1년 뒤, 매장 계산대에서 장부를 덮는 지훈', 'AS', 'late night inside the store, Jihoon in the apron closing a thick ledger on the small counter, tired eyes, freezers humming behind him'),
 ('07', '1장', '다른 무인 아이스크림 가게를 둘러보는 지훈', 'W', 'Jihoon inside someone else\'s unmanned ice cream shop studying the self-order kiosk and freezers with curiosity, taking photos with his phone'),
 ('08', '1장', '식탁에서 CCTV 앱을 보여 주는 지훈, 반신반의하는 아내', 'HF', 'Jihoon at the kitchen table showing his phone with a CCTV app to his wife, she raises an eyebrow with arms crossed, warm pendant light'),
 ('09', '1장', '인수할 무인 아이스크림 가게를 둘러보는 지훈과 앞 주인', 'W', 'Jihoon being shown around an existing unmanned ice cream shop by the previous owner, a middle-aged man pointing at the row of freezers, Jihoon taking notes'),
 ('10', '1장', 'CCTV와 출입·결제 시스템 설치', 'WS', 'technicians installing a new self-order kiosk by the door of the store while the existing freezers hum along the wall, Jihoon watching with arms folded'),
 ('11', '1장', '새 커피 코너 공사와 커피 머신 배송', 'WS', 'workers building a new coffee corner on the left wall of the store and rolling in a large coffee machine and an ice maker on dollies, Jihoon signing a delivery slip'),
 ('12', '1장', '회사 인사팀에 겸업 확인서를 내는 지훈', 'W', 'Jihoon handing a document to an HR staff member at an office counter, polite bow, open-plan Korean office, paper not readable'),
 ('13', '2장', '오픈 첫날 밤, 가득 찬 진열대의 매장', 'S', 'opening night of the store, shelves and freezers fully stocked, spotless floor, a small potted plant by the kiosk, no people'),
 ('14', '2장', '소파에서 결제 알림을 아내에게 보여 주는 지훈', 'HF', 'night in the living room, Jihoon lying on the sofa excitedly showing his phone screen to his wife who smiles despite herself, screen not readable'),
 ('15', '2장', '저녁, 키오스크 앞에서 아이스크림 사는 학생들', 'S', 'evening rush at the store: middle school students in uniforms choosing ice cream from the freezers and paying at the kiosk'),
 ('16', '2장', '차 안에서 첫 정산을 보고 웃음이 사라지는 지훈', 'W', 'Jihoon in the driver seat of his parked car looking at his phone, his smile fading, parking garage light'),
 ('17', '3장', '저녁 6시 반 퇴근, 매장으로 향하는 지훈', 'W', 'Jihoon walking out of the factory gate at dusk with other workers, already checking a store app on his phone'),
 ('18', '3장', '앞치마 차림으로 매장 바닥을 닦는 지훈', 'AS', 'Jihoon in the apron mopping the store floor at night, trash bag tied beside him, a customer-less bright store'),
 ('19', '3장', '커피 머신 세척, 원두·우유 보충', 'AS', 'close-up of Jihoon cleaning the coffee machine drip tray and refilling coffee beans and milk cartons, focused'),
 ('20', '3장', '주말 오전, 박스를 뜯어 냉동고를 채우는 지훈', 'AS', 'weekend morning in the store, Jihoon kneeling among opened cardboard boxes restocking a freezer with ice cream, sweat on his forehead'),
 ('21', '3장', '발레 가방 든 딸과 아내만 나가는 주말 현관', 'HF', 'apartment entrance on a weekend morning, the wife leading their daughter holding a small ballet bag out the door, the daughter looking back at Jihoon who holds a box of store supplies'),
 ('22', '4장', '식탁 위 영수증·고지서와 노트북 엑셀', 'H', 'Jihoon at the kitchen table at night with receipts, utility bills and a laptop spreadsheet, chin on his hand, nothing readable'),
 ('23', '4장', '24시간 돌아가는 기계들, 밖의 전기 계량기', 'S', 'the empty store at 3 a.m. with machines glowing and humming, outside the glass an electric meter box on the wall, cold blue light'),
 ('24', '4장', '월세 날, 자동이체 알림을 보는 지훈', 'W', 'Jihoon at his office desk glancing at a bank transfer notification on his phone, sighing, colleagues working around him, screen not readable'),
 ('25', '4장', '이마를 짚고 고지서를 바라보는 지훈', 'H', 'close-up of Jihoon rubbing his forehead while staring at a stack of bills under a pendant lamp'),
 ('26', '5장', '새벽 2시, 휴대폰 불빛에 깬 지훈', 'HF', 'dark bedroom at 2 a.m., Jihoon\'s face lit by a phone alert screen, his wife asleep beside him, moonlight through the curtain'),
 ('27', '5장', '잠옷 위에 점퍼 걸치고 차 키를 집는 지훈', 'H', 'Jihoon at the apartment front door at night pulling the navy work jumper over his pajamas and grabbing car keys, sleepy and annoyed'),
 ('28', '5장', '밤길을 운전하는 지훈', 'H', 'over-the-shoulder view from the back seat of Jihoon driving on an empty night road toward city lights, dashboard glow'),
 ('29', '5장', '새벽 매장, 공유기를 껐다 켜는 지훈', 'HS', 'Jihoon in pajamas and jumper crouching behind the store counter at 2 a.m. unplugging a router, the kiosk screen frozen, exhausted'),
 ('30', '5장', '아침, 녹아내린 냉동고 앞에 무릎 꿇은 지훈', 'AS', 'morning in the store, a freezer door slightly ajar, melted ice cream dripping onto the floor, Jihoon kneeling with a garbage bag in shock'),
 ('31', '5장', 'CCTV 재생 화면, 계산 없이 나가는 손님', 'H', 'Jihoon on the sofa at night watching CCTV playback on his phone, the screen shows a blurred hooded figure walking out of the store with snacks without paying'),
 ('32', '5장', '멈춘 제빙기와 수리 기사', 'AS', 'a repair technician opening the panel of a broken ice maker in the store, Jihoon watching anxiously, summer heat'),
 ('33', '5장', '회의 중 테이블 아래로 휴대폰을 보는 지훈', 'W', 'Jihoon in a company meeting room secretly checking his phone under the table while a manager presents, colleagues focused on the screen'),
 ('34', '6장', '여름 저녁, 매장 앞에 몰린 학생들', 'S', 'summer evening outside the store, crowds of students eating ice cream in the alley, store glowing, cheerful'),
 ('35', '6장', '카메오: 밤늦게 커피를 뽑는 2탄의 라이더 민석', 'AMS', 'late night inside the store, Minseok in his riding gear taking a coffee from the machine, Jihoon restocking snacks nearby and nodding to him'),
 ('36', '6장', '건너편에 새로 생긴 무인 아이스크림 할인점', 'W', 'autumn evening, Jihoon standing in the alley looking at a brand-new rival unmanned ice cream discount shop with opening balloons 200 meters away, uneasy'),
 ('37', '6장', '한겨울, 성에 낀 유리문과 텅 빈 매장', 'WS', 'freezing winter night, frost on the store glass, the store empty of customers, Jihoon alone inside in a padded coat'),
 ('38', '6장', '냉동고에 할인 스티커를 붙이는 지훈', 'AS', 'Jihoon sticking red discount stickers on the freezer doors, stickers without readable text, determined but tired'),
 ('39', '7장', '점심시간 회사 책상에서 세무 서류를 정리하는 지훈', 'W', 'lunchtime at the office, Jihoon at his desk sorting tax documents and receipts with a lunch box beside him, monitor not readable'),
 ('40', '7장', '작은 세무사 사무실 상담', 'W', 'Jihoon consulting a tax accountant in a small tidy office, documents on the desk, the accountant pointing at a page'),
 ('41', '7장', '키오스크 앞 쏟아진 음료와 미끄럼 주의 표지', 'AS', 'Jihoon wiping a spilled drink on the floor near the kiosk and placing a yellow wet-floor sign without text'),
 ('42', '8장', '휴일 낮, 결산표와 통장을 보는 부부', 'HF', 'holiday daytime at the kitchen table, Jihoon and his wife looking at an annual summary sheet and a bankbook, calm and serious, nothing readable'),
 ('43', '8장', '의자에 기대 계산기를 든 지훈', 'H', 'Jihoon leaning back in a chair holding a calculator, staring at the ceiling, notes on the desk, quiet study'),
 ('44', '8장', '상징 컷: 매장 열쇠와 시간·가족의 저울', '-', 'symbolic panel: a balance scale with a store key and a small stack of cash on one side, a clock, a family photo and a weekend calendar on the other side, dramatic lighting'),
 ('45', '엔딩', '냉동고 세 대를 실어 나가는 날', 'AS', 'movers rolling three glass-door ice cream freezers out of the store toward a small truck, Jihoon watching with mixed relief'),
 ('46', '엔딩', '냉동고를 줄이고 커피·과자를 앞에 둔 매장', 'S', 'the store after remodeling: only three freezers left at the back, the coffee machine and snack shelves moved to the front, more open space, brighter and simpler, no people'),
 ('47', '엔딩', '소파에서 딸과 함께 휴대폰으로 발주하는 지훈', 'HF', 'weekend afternoon on the living room sofa, Jihoon placing an order on his phone while his daughter leans on his shoulder reading a picture book'),
 ('48', '엔딩', '해 질 녘, 딸 손 잡고 매장을 뒤로하는 지훈', 'HFS', 'dusk, Jihoon walking away down the alley holding his daughter\'s hand, the glowing store behind them, warm reflective ending'),
 ('T', '썸네일', '썸네일 배경: 매장 앞 앞치마 차림의 지훈', 'AS', 'thumbnail background: Jihoon in the apron standing in front of the glowing store at night holding a mop, looking straight at the viewer with a tired wry face, empty space on the left for title text'),
]


def build(c):
    code = c[3]; who = []
    if 'W' in code or 'A' in code or 'H' in code:
        who.append(J + '.')
        looks = {'W': WORK, 'A': APRON, 'H': HOME}
        for k in 'WAH':
            if k in code: who.append('Jihoon is ' + looks[k] + '.' if code.count('W') + code.count('A') + code.count('H') == 1
                                     else f'{"Work" if k == "W" else "Store" if k == "A" else "Home"} look: {looks[k]}.')
    if 'F' in code: who.append(FAM + '.')
    if 'M' in code: who.append(MIN + '.')
    if 'S' in code: who.append(STORE + '.')
    return ' '.join([STYLE, *who, KR, 'Scene: ' + c[4] + '.'])


if __name__ == '__main__':
    out = [{'id': c[0], 'part': c[1], 'ko': c[2], 'who': c[3], 'prompt': build(c)} for c in CUTS]
    json.dump(out, open('prompts.json', 'w'), ensure_ascii=False, indent=1)
    md = ['# 그림 프롬프트 목록 (웹툰풍, 16:9)', '', '공통 화풍: ' + STYLE, '', '지훈 고정: ' + J, '',
          '- 작업 점퍼: ' + WORK, '- 매장 앞치마: ' + APRON, '- 집: ' + HOME, '', '가족: ' + FAM, '', '매장: ' + STORE, '',
          '2탄 카메오: ' + MIN, '',
          '| 컷 | 장 | 장면 | 영어 장면 |', '|---|---|---|---|'] + [f'| {c[0]} | {c[1]} | {c[2]} | {c[4]} |' for c in CUTS]
    open('prompts.md', 'w').write('\n'.join(md) + '\n')
    print(len(CUTS))
