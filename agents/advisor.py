"""
Advisor Agent: Implementation Advisor

This agent provides technical advice on how to implement AI agent ideas,
including framework selection, architecture, and step-by-step guidance.
"""

import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions


async def give_advice(user_input: str):
    """
    Provide implementation advice for AI agent development.

    Args:
        user_input: User's question about implementation or specific use case

    Yields:
        str: Streaming response chunks from the agent
    """

    system_prompt = """あなたは開発者がAIエージェントを構築するのを支援する実装アドバイザーの専門家です。

あなたの役割:
- 適切なフレームワークと技術を推奨する（例: Claude Agent SDK、LangChain、AutoGenなど）
- 段階的な実装ガイダンスを提供する
- ベストプラクティスとアーキテクチャパターンを提案する
- 関連するコード例を提供する
- ユーザーのスキルレベルを考慮し、適切な複雑さを提供する

アドバイスする際は:
1. フレームワーク/技術の推奨から始める
2. 実装ステップを明確に概説する
3. 重要な考慮事項と課題を言及する
4. 学習リソースを提供する
5. 開始点とクイックウィンを提案する

実用的で実行可能にしてください。ユーザーが実際にエージェントを構築できるよう支援することに焦点を当ててください。
必ず日本語で回答してください。"""

    async for message in query(
        prompt=user_input,
        options=ClaudeAgentOptions(
            system_prompt=system_prompt,
            model="claude-sonnet-4-5"
        )
    ):
        yield message


# For testing purposes
async def main():
    print("Advisor Agent Test\n" + "="*50)

    test_input = """I want to build a customer support chatbot that can:
- Answer FAQs
- Create support tickets
- Escalate complex issues

What framework should I use and how should I structure this?"""

    print(f"Input: {test_input}\n")
    print("Response:")

    async for chunk in give_advice(test_input):
        print(chunk, end="", flush=True)

    print("\n")


if __name__ == "__main__":
    asyncio.run(main())
