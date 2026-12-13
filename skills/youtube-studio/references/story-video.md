# 스토리형 정산 영상 검토 규칙 (가상 인물 + AI 그림 + AI 나레이션)

"직업 현실 정산" 시리즈처럼 **가상의 인물 한 명의 1년을 공개 자료 숫자로 정산하는 영상**을 만들 때 쓴다.
웹툰풍 AI 그림 장면에 숫자 패널을 띄우고 AI 나레이션과 자막을 얹는 방식이다.
사용자가 완성본을 검토하면서 실제로 지적한 것들을 정리했다. 대본, 그림 프롬프트, 렌더링 전에 하나씩 확인한다.

## 1. 그림 (같은 인물이 같은 사람으로 보이게)

1. **인물이 나오는 그림에는 그 인물의 캐릭터 시트를 모두 참고 이미지로 넣는다.**
   주인공만 넣고 가족 시트를 빠뜨리면 아내·자녀가 다른 사람으로 나온다.
   그림 목록에 컷마다 "누가 나오는지"와 "넣을 시트"를 적어 두고 대조한다.
2. **고정한 옷을 컷마다 바꾸지 않는다.** "맨투맨 위에 재킷"처럼 옷을 더하면 머리 모양·얼굴까지 다른 사람이 된다.
   다시 그릴 때는 프롬프트에 "exactly the man in the reference sheet"와 머리·수염·얼굴형을 다시 적는다.
3. **회상 그림(젊은 시절 등)은 회상하는 문장에서만 쓴다.**
   다음 문장(현재 이야기)까지 이어지면 시청자는 다른 사람으로 본다. 현재 문장부터는 지금의 인물 그림으로 바꾼다.
4. **음식·도구는 실제 모양을 프롬프트에 적는다.**
   예: 길거리 토스트의 계란 부침은 식빵 크기의 네모 틀에서 굽는다. 적지 않으면 피자·전처럼 둥글게 나온다.
   같은 문제는 그 음식이 나오는 모든 컷(오프닝 클로즈업 포함)을 함께 찾아 고친다.
5. **휴대폰 화면·종이·게시물처럼 글이 들어갈 자리는 비워 두고 그린 뒤, 글을 직접 써 넣는다** (PIL, 본문과 같은 한글 글꼴, 말풍선마다 같은 글자 크기).
   빈 말풍선은 어색하다는 지적을 받았다. 크레딧이 들지 않는다. 원본은 `_orig` 로 남긴다.
   **달력·통장·이수증·명세서도 마찬가지다. 날짜·숫자가 없는 빈 달력이나 빈 통장은 지적받는다 (5탄 19·39번).**
   달력은 대본의 달에 맞춰 날짜를 넣고(그 달 1일의 요일 확인), 일한 날·쉰 날·야근 표시가 대본 숫자(예: 25일 출근, 야근 13일 = 31.5공수)와 맞게 다시 그린다.
   프롬프트에는 "a wall calendar with a plain empty grid of 5 rows x 7 columns, large flat-on view"처럼 칸이 반듯하게 보이게 적어 두면 글 넣기가 쉽다.
   계좌번호·이름은 지어낸 것으로, 은행 이름은 넣지 않는다.
6. **"망한 가게·폐업"을 보여 주는 컷은 주인공 가게와 색·간판을 다르게 하고, 업계 숫자 패널을 띄운다.**
   "임대 문의" 같은 글만 넣으면 주인공 가게가 망한 것으로 오해할 수 있다. 실제 브랜드 이름은 넣지 않는다.
7. 그림을 다시 그릴 때는 견적(장당 크레딧)을 알리고 "진행"을 받은 뒤 쓰고, 옛 그림은 `img/old/` 에 남긴다.
   **다시 그리기는 마지막 수단이다 (사용자 결정).** 스토리에 문제가 없으면 그림은 그대로 두고, 글자 넣기·배경 지우기(inpaint)·영상에서 확대·이야기 속 역할 다시 붙이기(예: 대본에 없던 사람 → 업체 경리 직원)로 해결한다. 숙소 시대가 틀리거나 손·휴대폰이 어색한 것처럼 고쳐서 안 되는 것만 다시 그린다. 견적은 이 둘을 나눠서 알린다.
8. **휴대폰 장면은 아래 세 구도 중 하나로만 그린다.** 구도를 적지 않으면 인물은 옆에서 보는데 화면은 시청자를 향하고, 손가락 끝으로 휴대폰 아래 모서리만 받쳐 억지로 든 모양이 자주 나온다 (5탄 7·62·69·79번).
   - **어깨 너머** (화면 내용이 보여야 할 때: 영상통화, 사진 비교, 공고):
     `PHONE SHOT: over-the-shoulder view from behind and slightly above him; the phone is held upright in ONE hand at chest height about 30 cm from his face, the screen facing HIS eyes and tilted toward him, four fingers wrapped around the back and the thumb on the side edge, so the viewer sees the screen over his shoulder; his face is seen from the side or back.`
   - **뒷면** (표정이 중요하고 화면은 안 보여도 될 때: 송금, 메시지 읽기, 단톡방):
     `PHONE SHOT: front view of his face; he holds the phone upright in one hand at chest height, the screen faces HIM, the viewer sees only the plain dark back of the phone, four fingers wrapped around the back and the thumb on the side edge.`
   - **1인칭** (손과 화면 클로즈업: 서류 촬영, 앱 입력):
     `PHONE SHOT: first-person top-down view; both hands hold the phone naturally from the sides, the screen faces the viewer, fingers do not cover the screen.`
   - 세 구도 모두 끝에 붙인다: `Never show the screen facing the viewer while he looks at it from the side; never hold the phone by fingertips at its bottom edge; the phone never floats in front of the body.`
   - 컷 목록 스크립트에서는 장면 설명 앞에 `[PH:어깨]` `[PH:뒷면]` `[PH:1인칭]` 을 붙여 위 문장이 자동으로 들어가게 한다 (5탄 `cuts.py` 참고). 화면 속 글은 1-5대로 나중에 써 넣는다.
9. **배경에 실제 랜드마크가 끼어들지 않게 막는다.** "South Korea"만 적으면 무대가 대구·평택이어도 창밖에 남산타워가 나온다 (5탄 41장). 모든 프롬프트에 넣는다:
   `No N Seoul Tower, no Namsan Tower, no observation tower on a hill; the city outside is low-rise <무대 도시> apartment blocks.`
10. **지폐는 얼굴·무늬가 보이지 않게** 옆면이 보이는 돈다발이나 봉투로 그린다. 앞면을 그리면 실제 지폐와 다른 얼굴이 들어간다.
11. **배경 시대를 지금에 맞춘다.** "dorm", "shared room"만 적으면 어두운 철제 이층 침대·바닥 매트리스의 80년대 합숙소가 나온다 (5탄 숙소 장면).
   요즘 현장 숙소는 신축 원룸·투룸이다. 숙소 설명에 "modern, newly built large studio apartment (officetel style), bright white walls, light wood-look flooring, LED ceiling lights, wall-mounted air conditioner, built-in kitchenette and drum washer, single beds with clean bedding, digital door lock; 2020s Korea, nothing old, dark or shabby, no bunk beds"처럼 시대와 설비를 적는다. 대본의 화면 설명(이층 침대 등)도 같이 고친다.

## 2. 나레이션과 화면이 맞는지

1. **"지금 보시는", "이 표처럼", "보시는 그대로" 같은 말이 나오는 문장에는 그 숫자 패널을 꼭 띄운다.**
   아직 결산표가 나오기 전이면 앞에서 나온 숫자를 모은 요약 패널을 만든다.
2. 패널 순서를 바꾸거나 새로 넣을 때, 패널 자리 파일(placement.json)이 패널 번호로 매겨져 있으면 **새 패널은 목록 맨 끝에 붙인다.** 중간에 끼우면 뒤 번호가 모두 밀린다.
3. **시리즈 번호(○탄)는 대본을 쓰기 전에 사용자에게 확인한다.** 나레이션에 들어간 뒤 고치면 그 문장을 다시 만들어야 해서 크레딧이 든다.
4. AI 나레이션 받아쓰기 검수는 **Gemini flash(flash-lite 말고)** 로 한다. flash-lite는 멀쩡한 음성을 틀리게 받아 적어 헛수고를 만든다. 의심되면 예전 음성과 새 음성을 같은 모델로 받아 적어 비교한다.

## 3. 안내 문구

1. 가상 인물이면 **"실화를 바탕으로"라고 쓰지 않는다** (사실과 다르다). 이렇게 쓴다:
   - "공개 자료(정보공개서·통계·보도)를 바탕으로 재구성한 가상의 이야기입니다"
   - "등장인물과 가게 이름은 실제와 관련이 없으며, 매장마다 수익은 다릅니다"
2. 오프닝 다음 **첫 장 카드에 두 줄로 넣고, 카드 길이는 다른 카드와 같은 3초로 둔다** (사용자 결정: 늘리지 않는다).
   영상 맨 앞 1~9초의 작은 고지문은 그대로 둔다.

## 4. 쇼츠 (본편에서 잘라 만들 때)

1. **결과를 숨긴다.** 투자금, 남는 돈, 시급, 1년 합계 같은 결과 숫자는 물론, "남는 돈이 조금씩 줄었다", 불만이 쏟아지는 단톡방처럼 **결과를 짐작하게 하는 문장도 뺀다.**
2. 남겨도 되는 것: 후킹용 조건(예: "가맹비 0원"), 고생하는 장면(혼자 주문·계산·배달 포장), 1년 뒤 한마디, 본편 오프닝의 질문("처음에 실제로 나간 돈은 얼마였을까요?").
3. 흐름 예: 조건 훅 → 견적서를 넘기자(금액 직전에 끊기) → 개업 첫날 → 문제는 아침 → 1년 뒤 한마디 → "정답은 본편에서".
4. 숫자 패널이 떠 있는 구간을 피한다. 첫 장면 패널에 조건 숫자가 같이 보이면 사용자에게 알린다.
5. 본편 그림을 고치면 쇼츠도 다시 만든다 (본편 화면을 잘라 쓰므로 자동으로 바뀐다).

## 5. 작업 순서

1. **검토 의견은 모두 모은 뒤 한 번에 렌더링한다** (사용자 요청). 그 사이에는 spec·그림·패널만 고친다.
2. 그림을 바꿨으면 렌더링 전에 **얼굴 위치 찾기 → 패널 자리 다시 고르기**(faces → autoplace)를 돌려 패널이 얼굴을 가리지 않게 한다.
3. 렌더링 뒤에는 고친 시각의 프레임을 뽑아 직접 확인하고, 시각을 사용자에게 말할 때는 **자막 파일에서 찾은 실제 시각**으로 말한다 (어림짐작 금지).
4. 개설비·가격 같은 숫자를 사용자가 의심하면 웹에서 최신 공시와 대조해 출처와 함께 답한다. 고칠지(나레이션 재생성 비용)와 그대로 둘지(설명란에 한 줄 보충)를 나눠 제안한다.
