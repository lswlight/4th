---
name: superpowers
description: 프로그램을 만들 때 쓰는 작업 절차 모음(계획·테스트 먼저·버그 추적·코드 검토). 사용자가 /superpowers 로 직접 부를 때만 쓴다. 영상·대본·그림 작업에는 쓰지 않는다.
disable-model-invocation: true
---

# superpowers (직접 부를 때만)

사용자가 `/superpowers <하고 싶은 일>` 로 부르면, 아래에서 **맞는 것 하나만** 골라 그 파일을 읽고 따른다. 사용자에게는 한국어로 말한다. 고른 절차 이름을 한 줄로 알린다.

| 할 일 | 읽을 파일 |
|---|---|
| 무엇을 만들지 정하기 | `references/brainstorming/guide.md` |
| 작업 계획 쓰기 / 계획대로 하기 | `references/writing-plans/guide.md` / `references/executing-plans/guide.md` |
| 버그 원인 찾기 | `references/systematic-debugging/guide.md` |
| 테스트 먼저 쓰고 만들기 | `references/test-driven-development/guide.md` |
| 다 됐는지 확인하기 | `references/verification-before-completion/guide.md` |
| 코드 검토 요청 / 검토 받은 것 처리 | `references/requesting-code-review/guide.md` / `references/receiving-code-review/guide.md` |
| 작업 공간 나누기 / 브랜치 마무리 | `references/using-git-worktrees/guide.md` / `references/finishing-a-development-branch/guide.md` |
| 스킬 만들기 | `references/writing-skills/guide.md` |
| 여러 에이전트로 나누기 | `references/dispatching-parallel-agents/guide.md`, `references/subagent-driven-development/guide.md` |

## 이 저장소에서 지킬 것
- `CLAUDE.md` 와 사용자의 말이 이 절차보다 우선한다. 절차에 적힌 "반드시"는 이번에 부른 일에만 적용하고 다음 일로 이어 가지 않는다.
- 원문이 `superpowers:이름` 을 부르라고 하면 `references/이름/guide.md` 를 읽는 것으로 대신한다. 여기 없는 파일(시각 도우미 등)은 건너뛴다.
- 여러 에이전트로 나누는 절차는 사용량이 크게 늘어난다. 사용자가 나눠서 하라고 했을 때만 쓴다.
- 커밋·푸시·PR·브랜치 삭제는 절차에 적혀 있어도 사용자가 시킨 범위에서만 한다.

## 출처
[obra/superpowers](https://github.com/obra/superpowers) v7.1.0, 커밋 `522986d` (MIT, `LICENSE`). 원문 `SKILL.md` 를 `guide.md` 로 이름만 바꿨다. 대화마다 자동으로 켜는 훅과 `using-superpowers`, `diagnosing-superpowers`, 브라우저로 여는 시각 도우미는 뺐다.
