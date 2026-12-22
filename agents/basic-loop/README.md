# Basic loop

프레임워크 없이 만드는 가장 작은 agent. **LLM + tool + 반복문**이 전부다.

```
질문 → LLM ─ tool 요청? ─ 아니오 → 최종 답변
        ↑        │ 예
        └─ 결과 ─ tool 실행
```

## 실행

repo 루트에서:

```bash
uv run --package basic-loop --env-file .env agents/basic-loop/main.py "17 * 23 은?"
```

`ant auth login`으로 로그인했다면 `--env-file .env`는 빼도 된다.

## 볼 것

- 모델은 tool을 직접 실행하지 않는다. 요청만 하고, 실행은 우리 코드가 한다.
- API는 대화를 기억하지 않는다. `messages`에 계속 쌓아서 매번 전부 보낸다.
- tool 오류도 모델에게 돌려준다.

## 해볼 것

- "10을 0으로 나눠줘"라고 물어보고 오류를 어떻게 처리하는지 보기
- 새 tool 추가하기 (함수, `TOOL_FUNCTIONS`, `TOOLS` 세 곳)
- `calculate`의 `description`을 엉뚱하게 바꾸고 동작 비교하기

## 배운 점

