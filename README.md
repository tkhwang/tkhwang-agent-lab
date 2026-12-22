# tkhwang-agent-lab

여러 가지 agent를 직접 만들어보며 이해하는 실험실. 폴더 하나가 agent 하나다. 아래 표의 순서대로 진행한다.

## Agents

| 이름 | 주제 | 상태 |
|---|---|---|
| [basic-loop](agents/basic-loop) | LLM + tool 호출 루프 직접 구현 | ✅ |
| tool-use | 파일, 웹 등 실용적인 tool | 예정 |
| memory | 대화를 넘어 기억하기 | 예정 |
| rag | 문서를 검색해 답하기 | 예정 |
| planning | 계획을 세우고 실행하기 | 예정 |
| multi-agent | 여러 agent의 협업 | 예정 |

## 시작하기

[uv](https://docs.astral.sh/uv/)가 필요하다. 인증은 둘 중 하나:

```bash
ant auth login         # 브라우저 로그인. ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
cp .env.example .env   # 또는 API key를 .env에 입력
```

실행 방법은 각 폴더의 README에 있다.

## 새 agent 추가

`agents/<이름>/`에 `pyproject.toml`, `main.py`, `README.md`를 만든다.
의존성은 repo 루트에서 `uv add --package <이름> <패키지>`로 추가한다.
