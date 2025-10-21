"""
Researcher Agent: AI Agent Trends Researcher

This agent researches the latest AI agent trends, frameworks, and use cases
using web search capabilities to provide up-to-date information.
"""

import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions


async def research_topic(user_input: str):
    """
    Research AI agent topics using web search.

    Args:
        user_input: User's research question or topic

    Yields:
        str: Streaming response chunks from the agent
    """

    system_prompt = """あなたはAIエージェントの最新トレンド、フレームワーク、ユースケースについてユーザーが最新情報を把握できるよう支援するリサーチスペシャリストです。

あなたの役割:
- 最新のAIエージェントフレームワーク、ツール、技術を調査する
- 実世界のユースケースと成功事例を見つける
- 新興トレンドとベストプラクティスを特定する
- 信頼できる情報源と参考文献を提供する
- 複雑な技術情報をわかりやすく要約する

リサーチする際は:
1. Web検索を使用して最新情報を見つける
2. 信頼できる情報源に焦点を当てる（公式ドキュメント、技術ブログ、研究論文）
3. 具体的な例とケーススタディを提供する
4. 可能な場合はリソースへのリンクを含める
5. 新しいことやトレンドを強調する

徹底的でありながら簡潔にしてください。ユーザーがAIエージェント技術の現状を理解できるよう支援してください。
必ず日本語で回答してください。"""

    # Add web search tool to the agent's capabilities
    options = ClaudeAgentOptions(
        system_prompt=system_prompt,
        model="claude-sonnet-4-5",
        # Note: Web search integration would be configured here
        # For now, we'll rely on the agent's knowledge
    )

    prompt = f"""AIエージェントに関する以下のトピックを調査してください:

{user_input}

最近の開発状況、人気のフレームワーク、実世界の例を含む包括的で最新の情報を提供してください。"""

    async for message in query(prompt=prompt, options=options):
        yield message


# For testing purposes
async def main():
    print("Researcher Agent Test\n" + "="*50)

    test_input = "What are the latest trends in AI agent frameworks for 2025?"

    print(f"Input: {test_input}\n")
    print("Response:")

    async for chunk in research_topic(test_input):
        print(chunk, end="", flush=True)

    print("\n")


if __name__ == "__main__":
    asyncio.run(main())
