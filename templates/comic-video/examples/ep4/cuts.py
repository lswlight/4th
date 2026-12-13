"""4탄(편의점 1년, 53세 퇴직 부장) 그림 컷 목록. python3 cuts.py → prompts.json, prompts.md
화풍은 2·3탄과 같다. 주인공 얼굴은 2탄 민석(43세·무테안경·흰머리 몇 가닥·배 나온 체형),
3탄 지훈(39세·둥근 얼굴·홑꺼풀·검은 가르마 머리·안경 없음)과 겹치지 않게 정했다:
길고 각진 얼굴, 굵은 검은 뿔테 사각 안경, 짧게 깎은 희끗한 스포츠머리, 마르고 키 큰 체형."""
import json
STYLE = ("Korean webtoon comic art style, clean confident ink linework, cel-shaded coloring with soft gradients, "
         "one single full-frame cinematic illustration of a single moment, set in Bucheon, Gyeonggi-do, South Korea. "
         "No text, no letters, no readable signs, no numbers, no brand logos, no speech bubbles, no watermark.")
P = ("Jeonghun: ordinary-looking Korean man aged 53, tall and lean with a slight stoop, long angular face with prominent cheekbones "
     "and a narrow jaw, deep nasolabial lines and faint forehead wrinkles, thick straight dark eyebrows, "
     "thick black square horn-rimmed glasses, very short cropped salt-and-pepper hair (crew cut, mostly gray at the temples), "
     "clean-shaven, a small mole under his left eye, drawn in a grounded realistic webtoon style, not idealized")
SUIT = "wearing a charcoal business suit, white shirt and a plain navy tie, no logos"
VEST = "wearing a plain burgundy store work vest over a light gray collared polo shirt, dark trousers, no logos, no name tag text"
HOME = "wearing a navy knit cardigan over a plain gray T-shirt and beige cotton trousers"
WIFE = ("his wife Mijeong: Korean woman aged 51, short permed bob hair dark brown with a few gray strands, round soft face, "
        "small kind eyes, slightly plump build, no glasses; when working in the store she wears the same plain burgundy vest "
        "over a white long-sleeve shirt, otherwise a beige cardigan")
KIDS = ("their son, a 21-year-old university student with short black hair and a hoodie, and their daughter, "
        "an 18-year-old high school senior with a long straight ponytail in a school tracksuit")
PREV = ("the previous store owner: Korean man in his early 60s, bald on top with short white hair at the sides, "
        "gentle tired face, gray zip-up jacket")
NIGHT = "the night part-timer: Korean man in his mid-20s, messy black hair, black hoodie under the burgundy store vest"
DAYP = "a day part-timer: Korean woman in her early 20s, university student, low ponytail, burgundy store vest"
JIHOON = ("cameo of Jihoon from the previous episode: Korean man aged 39, slightly round face, small single-lidded eyes, "
          "short neat black hair with a side part, no glasses, navy zip-up work jumper")
STORE = ("the store: an 18-pyeong (about 60 square meters) Korean 24-hour franchise convenience store with NO brand name or logo anywhere, "
         "white interior with burgundy accents, a POS counter on the right with a wall of cigarette display shelves behind it, "
         "four rows of snack and grocery shelves, glass-door drink coolers along the back wall, a hot water station for cup noodles, "
         "a small window-side eat-in counter with stools, bright white lighting; the store sits on the ground-floor corner of a "
         "beige officetel building, with a glass storefront facing a narrow alley lined with other officetels")
KR = "Korean-style streets, officetel buildings and storefronts; Korean taxis are orange or white. No N Seoul Tower, no Namsan Tower."
INSIDE = "Camera is INSIDE the store."
ONE = ("IMPORTANT: one single image only, not a comic page, no multiple panels, no grid, no collage, no inset frames, "
       "no split screen. The reference sheets show appearance only; do not copy their layout.")

# 코드: W=정장 A=매장 조끼 H=평상복 F=아내 K=자녀 O=앞 점주 N=야간 알바 D=주간 알바 J=3탄 지훈 카메오
#       S=매장(바깥) I=매장 안(S 포함) -=인물 없음
CUTS = [
 ('C1', '인물', '정훈 캐릭터 시트: 정장·매장 조끼·평상복', 'WAH', 'character reference sheet of Jeonghun: front view and three-quarter view, left full-body in the business suit, middle full-body in the burgundy store vest holding a box of snacks, right full-body in the home cardigan, close-up of the face with the glasses and the mole, neutral gray background'),
 ('C2', '인물', '가족 시트: 아내 미정, 대학생 아들, 고3 딸', 'FK', 'character reference sheet of Jeonghun\'s wife Mijeong in both the burgundy store vest and the beige cardigan, standing with their son and daughter, front and three-quarter views, neutral gray background'),
 ('C3', '배경', '매장 기준 그림: 밤의 매장 안팎', 'S', 'establishing view of the store at night from the alley, warm glowing glass storefront on the corner of the officetel building, interior clearly visible through the glass, no people'),
 # 오프닝
 ('01', '오프닝', '새벽 3시, 허리를 짚고 컵라면 국물을 닦는 정훈', 'AI', '3 a.m. inside the empty store, Jeonghun in the vest bending with one hand on his lower back, wiping spilled cup-noodle broth off the floor with a mop, fluorescent light, tired'),
 ('02', '오프닝', '불 켜진 편의점들이 이어진 밤 동네', '-', 'a Korean residential neighborhood at night seen from slightly above, several brightly lit convenience stores glowing on street corners between apartment and officetel buildings'),
 ('03', '오프닝', '회사 책상 위 희망퇴직 서류 앞의 정훈', 'W', 'Jeonghun in the suit sitting at his office desk staring at a voluntary retirement document and a pen, colleagues blurred in the background, paper not readable'),
 ('04', '오프닝', '골목 코너의 편의점 외관, 밤', 'S', 'the store exterior at night on the officetel corner, the sign HARU 25 clearly visible on the burgundy fascia, a few customers going in and out, warm light spilling onto the alley'),
 ('05', '오프닝', '새벽, 계산대에서 장부를 덮는 정훈', 'AI', 'dawn inside the store, Jeonghun in the vest at the counter closing a thick ledger, pale blue light through the glass, wry exhausted face'),
 # 1장
 ('06', '1장', '인사팀 면담실', 'W', 'a small meeting room, Jeonghun in the suit sitting across from an HR manager who slides a folder toward him, tense silence'),
 ('07', '1장', '책상 짐을 상자에 담아 나가는 정훈', 'W', 'Jeonghun carrying a cardboard box of his desk belongings through an office corridor, a framed family photo on top, colleagues glancing'),
 ('08', '1장', '집에서 채용 공고를 보는 정훈', 'H', 'night at home, Jeonghun in the cardigan at a desk scrolling job listings on a laptop, reading glasses pushed up, screen not readable'),
 ('09', '1장', '일요일 저녁 가족 회의', 'HFK', 'Sunday evening at the dining table of a modest Bucheon apartment, Jeonghun, his wife, son and daughter sitting around dinner, Jeonghun explaining with open hands, the wife worried'),
 ('10', '1장', '걱정스러운 아내의 얼굴', 'F', 'close-up of the wife at the dining table in the beige cardigan, holding a cup, eyebrows drawn together, asking a worried question'),
 ('11', '1장', '앞 점주와 함께 매장을 둘러보는 정훈', 'HOI', 'daytime inside the store, the previous owner showing Jeonghun in the cardigan around the shelves, Jeonghun taking notes on a small notebook'),
 ('12', '1장', '앞 점주가 정산 자료를 보여 주는 장면', 'HOI', 'the back office of the store, the previous owner pointing at a printed sales statement on a small desk, Jeonghun leaning in, papers not readable'),
 ('13', '1장', '재고 실사: 창고 상자를 세는 두 사람', 'HOI', 'the stockroom of the store, Jeonghun and the previous owner counting boxes of snacks and drinks with a clipboard, cardboard boxes stacked to the ceiling'),
 ('14', '1장', '가맹계약서에 도장 찍는 정훈', 'H', 'a franchise office meeting table, Jeonghun pressing his name seal on a contract, a staff member across the table, documents not readable'),
 # 2장
 ('15', '2장', '포스기 매출 화면을 보는 정훈', 'AI', 'Jeonghun in the vest at the POS counter looking at the sales screen with a hopeful face, screen glow on his glasses, screen not readable'),
 ('16', '2장', '계산대 뒤 담배 진열장', 'I', 'close view of the wall of cigarette display shelves behind the counter, colorful packs in neat rows without readable branding, no people'),
 ('17', '2장', '새벽 사무실, 본사 정산서 맨 아래 줄을 짚는 정훈', 'AI', 'the small back office of the store before dawn, Jeonghun in the vest sitting at a cluttered desk holding the monthly settlement statement from headquarters, a very long POS receipt roll spilling off the desk and curling onto the floor, his finger pressed on the last line at the bottom of the statement, stiff tired face, desk lamp, calculator, no readable text or numbers'),
 ('18', '2장', '24시간 돌아가는 음료 냉장고 줄', 'I', 'the row of glass-door drink coolers glowing and humming at night in the empty store, cold blue light, no people'),
 ('19', '2장', '유통기한 지난 도시락을 폐기 봉투에 담는 정훈', 'AI', 'Jeonghun in the vest dropping expired lunch boxes and triangle kimbap into a large trash bag, regretful expression'),
 ('20', '2장', '밤 식탁에서 계산기를 두드리는 정훈', 'H', 'night at the kitchen table, Jeonghun in the cardigan punching a calculator beside a notebook of figures, pendant lamp, nothing readable'),
 # 3장
 ('21', '3장', '새벽 6시, 셔터를 올리는 정훈', 'AS', 'dawn, Jeonghun in the vest pulling up the metal shutter of the store, the lit sign HARU 25 above him, the alley still dark blue, streetlights on'),
 ('22', '3장', '물류 상자 검수', 'AI', 'early morning inside the store, Jeonghun checking delivery boxes with a handheld scanner, stacks of crates of lunch boxes and milk'),
 ('23', '3장', '출근길 아침, 계산대 앞 손님 줄', 'AI', 'morning rush, a line of office workers with coffee and kimbap waiting at the counter, Jeonghun scanning items quickly'),
 ('24', '3장', '택배 접수와 공과금 수납', 'AI', 'Jeonghun at the counter weighing a parcel for a customer while another customer waits with a utility bill, busy'),
 ('25', '3장', '벽에 붙은 알바 근무표', 'I', 'close-up of a handwritten weekly work schedule grid taped on the stockroom wall, colored marker blocks, nothing readable'),
 ('26', '3장', '밤 10시, 야간 알바가 계산대에 서는 장면', 'ANI', 'night inside the store, the night part-timer taking over the counter, Jeonghun handing him the keys and leaving in the background'),
 ('27', '3장', '첫 정산서를 들고 굳은 정훈', 'HF', 'the living room at night, Jeonghun in the cardigan holding the first monthly settlement paper with a stunned face, his wife looking over his shoulder, paper not readable'),
 # 4장
 ('28', '4장', '밤 10시, 야간 근무를 시작하는 정훈', 'AI', '10 p.m. inside the store, Jeonghun in the vest tying on the vest and taking his place behind the counter, the street dark outside'),
 ('29', '4장', '자정 넘어 컵라면을 사 가는 손님들', 'AI', 'past midnight, a delivery rider and a tired office worker buying cup noodles, Jeonghun at the counter, the hot water station steaming'),
 ('30', '4장', '새벽 3시, 물류차 상자를 나르는 정훈', 'AS', '3 a.m. outside the store, the lit sign HARU 25 above the entrance, a delivery truck at the curb, Jeonghun carrying a stack of plastic crates of bread and lunch boxes alone'),
 ('31', '4장', '창밖이 밝아 오는 새벽, 바닥을 닦는 정훈', 'AI', 'early dawn inside the store, Jeonghun mopping the floor, the sky outside the glass turning pale, exhausted'),
 ('32', '4장', '앞치마 대신 조끼를 걸치는 아내', 'FI', 'late morning inside the store, the wife putting on the burgundy vest behind the counter, determined calm face'),
 ('33', '4장', '점심 피크, 아내가 계산하는 장면', 'FI', 'lunch rush inside the store, the wife scanning lunch boxes for a line of office workers, busy'),
 ('34', '4장', '낮에 커튼을 친 방에서 자려는 정훈', 'H', 'daytime bedroom with blackout curtains, Jeonghun lying on the bed with an eye mask pushed up, staring at the ceiling, unable to sleep'),
 # 5장
 ('35', '5장', '알바 면접', 'ADI', 'the store eat-in counter, Jeonghun in the vest interviewing a young female applicant, a resume paper between them, not readable'),
 ('36', '5장', '단톡방 메시지가 쏟아지는 휴대폰', '-', 'close-up of a hand holding a smartphone with a chat app full of message bubbles without readable text, kitchen background blurred'),
 ('37', '5장', '새벽 2시, 울리는 휴대폰에 깬 정훈', 'HF', 'dark bedroom at 2 a.m., Jeonghun sitting up in bed answering a glowing phone, his wife asleep beside him'),
 ('38', '5장', '취객이 진열대를 넘어뜨린 매장', 'NI', 'night inside the store, a drunk man shouting at the counter, a knocked-over snack shelf and broken bottles on the floor, the frightened night part-timer behind the counter'),
 ('39', '5장', '잠옷 위에 점퍼를 걸치고 차 키를 집는 정훈', 'H', 'apartment entrance at night, Jeonghun pulling a padded jacket over his pajamas and grabbing car keys, urgent'),
 ('40', '5장', '깨진 병을 치우는 정훈과 겁먹은 알바', 'HNI', 'inside the store at night after the incident, Jeonghun in pajamas and jacket sweeping broken glass, the night part-timer sitting shaken on a stool, a police officer taking notes near the door'),
 ('41', '5장', '병원에서 혈압을 재는 정훈', 'H', 'a clinic room, Jeonghun in the cardigan with a blood pressure cuff on his arm, the doctor looking at the monitor with concern, screen not readable'),
 ('42', '5장', '새벽 현관, 아내가 기다리는 장면', 'HF', 'dawn at the apartment entrance, Jeonghun coming home exhausted, his wife waiting in the dim hallway in her cardigan, serious and sad'),
 # 6장
 ('43', '6장', '출입 인증기를 설치하는 기사', 'AI', 'daytime, a technician installing a card-reader access device beside the glass door of the store, Jeonghun watching with arms folded'),
 ('44', '6장', '무인 첫날 밤, CCTV 앱을 보는 정훈', 'HF', 'over-the-shoulder view from behind Jeonghun as he lies in bed at night holding his phone up in front of his face; the phone screen faces Jeonghun and the camera looks past his shoulder at the screen, which shows a CCTV view of the brightly lit empty store with nobody inside, no text; his face is seen only partly from the side, lit by the screen glow; the wife asleep beside him in the dark bedroom'),
 ('45', '6장', '무인 시간의 매장, 셀프 계산대 앞 손님(지훈 카메오)', 'JI', 'late night inside the unmanned store, dimmed lights, no staff, Jihoon in his work jumper paying for a can of coffee at a self-checkout kiosk'),
 ('46', '6장', '가림막이 내려진 담배 진열장', 'I', 'night inside the unmanned store, a plain rolling shutter pulled down over the cigarette display wall behind the empty counter, no people'),
 ('47', '6장', '야간 알바와 작별하는 정훈', 'ANI', 'morning in the store, Jeonghun shaking hands with the night part-timer who holds his backpack, both a little awkward'),
 ('48', '6장', '낮에 함께 일하는 부부', 'AFI', 'bright daytime inside the store, Jeonghun restocking drinks while his wife works the counter, both in burgundy vests'),
 ('49', '6장', '정산서를 보며 처음 웃는 부부', 'HF', 'evening living room, Jeonghun and his wife sitting on the sofa looking at a settlement paper, a faint relieved smile, paper not readable'),
 # 7장
 ('50', '7장', '가맹계약서·근로계약서에 형광펜', 'H', 'close-up of Jeonghun\'s hands highlighting clauses in a franchise contract and a part-time employment contract on the kitchen table, text not readable'),
 ('51', '7장', '세무사 사무실 상담', 'H', 'a small tax accountant office, Jeonghun in the cardigan listening as the accountant points at a document, files on shelves'),
 ('52', '7장', '건강보험 고지서를 들여다보는 정훈', 'H', 'Jeonghun at the kitchen table holding a national health insurance bill close to his glasses, frowning, paper not readable'),
 ('53', '7장', '상징: 정산서 뒤에 숨은 사장의 시간', '-', 'symbolic illustration: a sales statement sheet lying on a counter casting a long shadow shaped like a tired man working at night, a wall clock above'),
 # 8장
 ('54', '8장', '휴일 낮, 1년 결산표를 사이에 둔 부부', 'HF', 'holiday daytime at the kitchen table, Jeonghun and his wife sitting across from each other with an annual summary sheet and a bankbook between them, calm and serious, nothing readable'),
 ('55', '8장', '상징: 시간과 돈의 저울', '-', 'symbolic illustration: a balance scale with a large pile of clocks and two burgundy vests on one side and a small stack of banknotes on the other, dramatic lighting'),
 ('56', '8장', '서울 번화가의 붐비는 편의점', '-', 'a busy convenience store on a crowded downtown street at night, customers lined up inside, bright city lights, no logos, contrasting with a quiet neighborhood'),
 ('57', '8장', '셔터가 내려간 다른 편의점', '-', 'a closed HARU 25 convenience store branch in another neighborhood: the faded, dirty, unlit burgundy sign HARU 25 above, its shutter pulled down, through the glass door gap empty shelves and an unplugged empty ice cream freezer, plastic outdoor tables and chairs stacked by the wall, a blank paper notice taped on the shutter, no people anywhere on the street, gloomy evening'),
 ('58', '8장', '의자에 기대 계산기를 든 정훈', 'H', 'Jeonghun leaning back in a chair at home holding a calculator, staring at the ceiling, notes on the table, quiet'),
 # 엔딩
 ('59', '엔딩', '밤 10시, 태블릿의 무인 전환 버튼을 누르는 정훈', 'AI', '10 p.m. inside the store, Jeonghun pressing a button on a tablet beside the counter, the store lights dimming a step, a small green light glowing on the door access device'),
 ('60', '엔딩', '부부가 함께 매장을 나서는 뒷모습', 'AFS', 'night, back view of Jeonghun and his wife walking out of the glowing store side by side into the alley, his hand on her shoulder'),
 ('61', '엔딩', '골목을 비추는 간판 불빛', 'S', 'wide shot of the officetel alley at night, the store sign HARU 25 glowing brightly on the corner, the couple small in the distance walking away'),
 ('62', '엔딩', '다음 날 아침, 다시 셔터를 올리는 부부', 'AFS', 'next morning, Jeonghun and his wife raising the store shutter together under the sign HARU 25, soft morning sun, a small determined smile'),
 ('T', '썸네일', '썸네일 배경: 매장 앞 조끼 차림의 정훈 부부', 'AFS', 'thumbnail background: Jeonghun and his wife in burgundy vests standing in front of the glowing store at night, the sign HARU 25 glowing above them, Jeonghun holding a mop upright with the full mop head resting on the ground clearly visible, looking straight at the viewer with a tired wry face, empty space on the left for title text'),
]

LOOK = {'W': SUIT, 'A': VEST, 'H': HOME}
NAME = {'W': 'Office look', 'A': 'Store look', 'H': 'Home look'}


def build(c):
    code = c[3]; who = []
    looks = [k for k in 'WAH' if k in code]
    if looks:
        who.append(P + '.')
        if len(looks) == 1: who.append('Jeonghun is ' + LOOK[looks[0]] + '.')
        else: who += [f'{NAME[k]}: {LOOK[k]}.' for k in looks]
    for k, d in (('F', WIFE), ('K', KIDS), ('O', PREV), ('N', NIGHT), ('D', DAYP), ('J', JIHOON)):
        if k in code: who.append(d + '.')
    if 'S' in code or 'I' in code: who.append(STORE + '.')
    if 'I' in code: who.append(INSIDE)
    if c[0] in ('C1', 'C2'):  # 인물 시트는 여러 모습을 한 장에 두는 게 목적이라 '한 장면' 문장을 뺀다
        st = STYLE.replace('one single full-frame cinematic illustration of a single moment, ', '')
        return ' '.join([st, *who, 'Scene: ' + c[4] + '.', 'Clean character turnaround sheet on one canvas, consistent face in every view.'])
    return ' '.join([STYLE, *who, KR, 'Scene: ' + c[4] + '.', ONE])


SIGN = {'04', '21', '30', '57', '61', '62', 'T'}
SIGNTXT = ("The ONLY text allowed in the whole image is the store sign: the fictional convenience store brand name HARU 25 "
           "in bold white sans-serif capital letters on the burgundy fascia band, spelled exactly H-A-R-U space 2-5. "
           "No other text, letters or numbers anywhere, no other logos.")


def build_sign(c):
    p = build(c).replace("No text, no letters, no readable signs, no numbers, no brand logos, no speech bubbles, no watermark.",
                         "No speech bubbles, no watermark.")
    p = p.replace("with NO brand name or logo anywhere", "branded HARU 25 (a fictional chain)")
    return p.replace(' Scene: ', ' ' + SIGNTXT + ' Scene: ', 1)


if __name__ == '__main__':
    out = [{'id': c[0], 'part': c[1], 'ko': c[2], 'who': c[3], 'prompt': build_sign(c) if c[0] in SIGN else build(c)} for c in CUTS]
    json.dump(out, open('prompts.json', 'w'), ensure_ascii=False, indent=1)
    md = ['# 4탄 그림 프롬프트 목록 (웹툰풍, 16:9)', '', '공통 화풍: ' + STYLE, '', '정훈 고정: ' + P, '',
          '- 정장: ' + SUIT, '- 매장 조끼: ' + VEST, '- 평상복: ' + HOME, '', '아내: ' + WIFE, '', '자녀: ' + KIDS, '',
          '앞 점주: ' + PREV, '', '야간 알바: ' + NIGHT, '', '주간 알바: ' + DAYP, '', '3탄 카메오: ' + JIHOON, '',
          '매장: ' + STORE, '', '끝에 붙이는 문장: ' + ONE, '',
          '| 컷 | 장 | 장면 | 영어 장면 |', '|---|---|---|---|'] + [f'| {c[0]} | {c[1]} | {c[2]} | {c[4]} |' for c in CUTS]
    open('prompts.md', 'w').write('\n'.join(md) + '\n')
    print(len(CUTS))
