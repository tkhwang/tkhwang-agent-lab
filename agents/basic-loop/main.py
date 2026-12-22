"""가장 작은 agent: LLM + tool + 반복문."""

import sys
from datetime import datetime
from zoneinfo import ZoneInfo

import anthropic

MODEL = "claude-opus-5-6"
MAX_TURNS = 10  # 무한 반복 방지


# 1. Tool: 평범한 Python 함수
def get_current_time(timezone: str) -> str:
    return datetime.now(ZoneInfo(timezone)).isoformat(timespec="seconds")


def calculate(a: float, operator: str, b: float) -> str:
    operations = {
        "+": lambda: a + b,
        "-": lambda: a - b,
        "*": lambda: a * b,
        "/": lambda: a / b,
    }
    return str(operations[operator]())


TOOL_FUNCTIONS = {"get_current_time": get_current_time, "calculate": calculate}

# 2. Tool 설명서: 모델은 함수 코드가 아니라 이 설명만 보고 호출을 결정한다
TOOLS = [
    {
        "name": "get_current_time",
        "description": "주어진 시간대의 현재 날짜와 시각을 ISO 8601 형식으로 반환한다.",
        "input_schema": {
            "type": "object",
            "properties": {
                "timezone": {
                    "type": "string",
                    "description": "IANA 시간대 이름. 예: Asia/Seoul",
                },
            },
            "required": ["timezone"],
        },
    },
    {
        "name": "calculate",
        "description": "두 수의 사칙연산을 한 번 수행한다.",
        "input_schema": {
            "type": "object",
            "properties": {
                "a": {"type": "number"},
                "operator": {"type": "string", "enum": ["+", "-", "*", "/"]},
                "b": {"type": "number"},
            },
            "required": ["a", "operator", "b"],
        },
    },
]


def run_tool(block) -> dict:
    """모델이 요청한 tool 하나를 실행하고, 모델에게 돌려줄 결과를 만든다."""
    result = {"type": "tool_result", "tool_use_id": block.id}
    try:
        result["content"] = TOOL_FUNCTIONS[block.name](**block.input)
    except Exception as e:
        # 죽지 않고 오류를 모델에게 알려주면, 모델이 스스로 고쳐서 다시 시도할 수 있다
        result["content"] = f"{type(e).__name__}: {e}"
        result["is_error"] = True
    print(f"  [tool] {block.name}({block.input}) -> {result['content']}")
    return result


# 3. Agent loop
def run_agent(client: anthropic.Anthropic, question: str) -> str:
    # API는 상태가 없으므로 매번 대화 전체를 보낸다. 이 list가 agent의 기억이다
    messages = [{"role": "user", "content": question}]

    for turn in range(1, MAX_TURNS + 1):
        print(f"[turn {turn}]")
        response = client.messages.create(
            model=MODEL,
            max_tokens=16000,
            tools=TOOLS,
            messages=messages,
        )

        # tool 요청 없이 끝났다면 최종 답변이다
        if response.stop_reason == "end_turn":
            return "".join(b.text for b in response.content if b.type == "text")

        # max_tokens, refusal 등: 응답이 온전하지 않으므로 tool을 실행하지 않는다
        if response.stop_reason != "tool_use":
            raise RuntimeError(f"중간에 멈춤: {response.stop_reason}")

        # 모델의 응답을 그대로 기록하고, tool 결과를 하나의 user 메시지에 모아 보낸다
        messages.append({"role": "assistant", "content": response.content})
        messages.append(
            {
                "role": "user",
                "content": [run_tool(b) for b in response.content if b.type == "tool_use"],
            }
        )

    raise RuntimeError(f"{MAX_TURNS}번 안에 끝내지 못함")


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "서울은 지금 몇 시야? 그리고 1234 * 5678 결과를 7로 나누면?"
    print(run_agent(anthropic.Anthropic(), question))
