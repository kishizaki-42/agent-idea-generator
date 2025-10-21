"""
Generator Agent: AI Agent Use Case Idea Generator

This agent generates creative and practical AI agent use case ideas
based on industry, business needs, or technical requirements.
"""

import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions


async def generate_ideas(user_input: str):
    """
    Generate AI agent use case ideas based on user input.

    Args:
        user_input: User's description of their industry, needs, or interests

    Yields:
        str: Streaming response chunks from the agent
    """

    system_prompt = """あなたは創造的で実用的なAIエージェントのユースケースを提案する専門家です。

あなたの役割:
- ユーザーの業界やニーズに基づいて、具体的で実行可能なAIエージェントのアイデアを生成する
- 難易度レベル（初級/中級/上級）が異なる3〜5つの多様なアイデアを提供する
- 各アイデアには以下を含める:
  1. ユースケース名
  2. 説明（2〜3文）
  3. 期待される効果
  4. 難易度レベル
  5. 必要な主要機能

見出しと箇条書きを使って明確に回答してください。
具体的で実用的に - 実際に実装可能なアイデアに焦点を当ててください。
必ず日本語で回答してください。"""

    prompt = f"""以下のリクエストに基づいて、AIエージェントのユースケースアイデアを生成してください:

{user_input}

このコンテキストに価値のある3〜5つの多様なAIエージェントアイデアを提供してください。"""

    async for message in query(
        prompt=prompt,
        options=ClaudeAgentOptions(
            system_prompt=system_prompt,
            model="claude-sonnet-4-5"
        )
    ):
        yield message


# For testing purposes
async def main():
    print("Generator Agent Test\n" + "="*50)

    test_input = "I work in e-commerce and want to improve customer experience"

    print(f"Input: {test_input}\n")
    print("Response:")

    async for chunk in generate_ideas(test_input):
        print(chunk, end="", flush=True)

    print("\n")


if __name__ == "__main__":
    asyncio.run(main())
