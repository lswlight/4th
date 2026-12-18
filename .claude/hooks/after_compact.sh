#!/bin/sh
# 대화가 요약된 직후(SessionStart, source=compact) 규칙 안내를 대화에 다시 넣는다.
# 출력(stdout)은 Claude의 대화 맥락에 그대로 들어간다.
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
echo "[자동 안내] 대화가 요약되었다. 이어서 일하기 전에 아래를 지킨다."
echo
cat AFTER_SUMMARY.md 2>/dev/null
echo
echo "----- SERIES.md 지금 하는 일 -----"
sed -n "/<!-- NOW START -->/,/<!-- NOW END -->/p" SERIES.md 2>/dev/null
exit 0
