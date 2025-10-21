"""
Workflow Agent: Orchestrates multiple agents to work together

This agent coordinates the generator, advisor, and researcher agents
to provide a comprehensive AI agent development learning experience.
"""

import asyncio
from typing import AsyncGenerator
from .generator import generate_ideas
from .advisor import give_advice
from .researcher import research_topic


async def run_workflow(user_input: str) -> AsyncGenerator[str, None]:
    """
    Run the complete workflow: generator -> advisor with researcher support.

    Args:
        user_input: User's initial request

    Yields:
        str: Streaming response chunks from all agents
    """

    # Phase 1: Generate Ideas
    yield "\n## 📝 フェーズ1: アイデア生成\n\n"

    ideas_response = ""
    async for chunk in generate_ideas(user_input):
        if isinstance(chunk, str):
            yield chunk
            ideas_response += chunk
        elif hasattr(chunk, 'content'):
            for block in chunk.content:
                if hasattr(block, 'text'):
                    yield block.text
                    ideas_response += block.text

    # Phase 2: Implementation Advice
    yield "\n\n---\n\n## 🎓 フェーズ2: 実装アドバイス\n\n"

    advice_prompt = f"""上記のアイデアの中から、初心者が最も学習効果が高いと思われるものを1つ選び、
その実装方法について段階的なガイダンスを提供してください。

生成されたアイデア:
{ideas_response}

実装ステップ、推奨フレームワーク、学習リソースを含めてアドバイスしてください。"""

    async for chunk in give_advice(advice_prompt):
        if isinstance(chunk, str):
            yield chunk
        elif hasattr(chunk, 'content'):
            for block in chunk.content:
                if hasattr(block, 'text'):
                    yield block.text

    yield "\n\n✅ ワークフロー完了!"


async def call_researcher_for_context(topic: str) -> str:
    """
    Call the researcher agent to gather information on a specific topic.

    Args:
        topic: Research topic

    Returns:
        str: Research results
    """
    research_result = ""
    async for chunk in research_topic(topic):
        if isinstance(chunk, str):
            research_result += chunk
        elif hasattr(chunk, 'content'):
            for block in chunk.content:
                if hasattr(block, 'text'):
                    research_result += block.text

    return research_result


# For testing purposes
async def main():
    print("Workflow Agent Test\n" + "="*50)

    test_input = "AIコンサルタントとして、クライアントに提案できるAIエージェントのアイデアが欲しい"

    print(f"Input: {test_input}\n")
    print("Response:\n")

    async for chunk in run_workflow(test_input):
        print(chunk, end="", flush=True)

    print("\n")


if __name__ == "__main__":
    asyncio.run(main())
