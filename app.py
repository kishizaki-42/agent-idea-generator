"""
AI Agent Idea Generator - Streamlit Application

This application provides an interactive interface to three AI agents:
1. Generator: Generates AI agent use case ideas
2. Advisor: Provides implementation advice
3. Researcher: Researches latest AI agent trends
"""

import os
import asyncio
import streamlit as st
from dotenv import load_dotenv
from agents.generator import generate_ideas
from agents.advisor import give_advice
from agents.researcher import research_topic
from agents.workflow import run_workflow

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AIエージェントアイデア生成ツール",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .agent-card {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f0f2f6;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)


def check_api_key():
    """Check if ANTHROPIC_API_KEY is set"""
    if not os.getenv("ANTHROPIC_API_KEY"):
        st.error("❌ ANTHROPIC_API_KEYが見つかりません!")
        st.info(".envファイルにAPIキーを設定してください")
        st.code("ANTHROPIC_API_KEY=your-api-key-here", language="bash")
        st.stop()


def initialize_session_state():
    """Initialize Streamlit session state"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "current_agent" not in st.session_state:
        st.session_state.current_agent = "ワークフロー"


async def stream_agent_response(agent_func, user_input):
    """
    Stream agent response to Streamlit

    Args:
        agent_func: The agent function to call
        user_input: User's input message
    """
    response_placeholder = st.empty()
    full_response = ""

    async for chunk in agent_func(user_input):
        # Handle different message types from Claude Agent SDK
        if isinstance(chunk, str):
            # Plain string chunk
            full_response += chunk
        elif hasattr(chunk, 'content'):
            # AssistantMessage with content blocks
            for block in chunk.content:
                if hasattr(block, 'text'):
                    full_response += block.text
        elif hasattr(chunk, 'data') and chunk.data.get('type') == 'system':
            # SystemMessage - skip (init messages)
            continue
        # Skip other message types (ResultMessage, etc.)

        response_placeholder.markdown(full_response + "▌")

    response_placeholder.markdown(full_response)
    return full_response


def main():
    """Main application function"""

    # Check API key
    check_api_key()

    # Initialize session state
    initialize_session_state()

    # Header
    st.markdown('<div class="main-header">🤖 AIエージェントアイデア生成ツール</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">AIエージェントの活用アイデアを探索し、実装方法を学びましょう</div>', unsafe_allow_html=True)

    # Sidebar - Agent Selection
    with st.sidebar:
        st.header("🎯 エージェント選択")

        agent_choice = st.radio(
            "モードを選択:",
            ["ワークフロー", "アイデア生成", "実装アドバイザー", "リサーチャー"],
            index=["ワークフロー", "アイデア生成", "実装アドバイザー", "リサーチャー"].index(st.session_state.current_agent),
            help="使用するモードを選択してください"
        )

        # Update current agent if changed
        if agent_choice != st.session_state.current_agent:
            st.session_state.current_agent = agent_choice
            st.session_state.messages = []  # Clear chat history on agent change

        st.divider()

        # Agent descriptions
        st.subheader("📚 モードガイド")

        with st.expander("🔄 ワークフロー (推奨)", expanded=(agent_choice == "ワークフロー")):
            st.markdown("""
            **統合ワークフロー**

            アイデア生成 → 実装アドバイスの流れで自動連携:
            1. AIエージェントのアイデアを複数生成
            2. 最適なアイデアを選択
            3. 実装方法を段階的にアドバイス
            4. 必要に応じて最新情報をリサーチ

            *例:* "AIコンサルタントとして提案できるエージェントのアイデアが欲しい"
            """)

        with st.expander("💡 アイデア生成", expanded=(agent_choice == "アイデア生成")):
            st.markdown("""
            **AIエージェント活用アイデア生成**

            以下に基づいて創造的なAIエージェントのユースケースを生成:
            - あなたの業界またはビジネスドメイン
            - 解決したい具体的な課題
            - 技術的な興味

            *例:* "Eコマース向けのAIエージェントのアイデアを提案して"
            """)

        with st.expander("🎓 実装アドバイザー", expanded=(agent_choice == "実装アドバイザー")):
            st.markdown("""
            **実装アドバイザー**

            以下について技術的なガイダンスを提供:
            - フレームワーク選択
            - アーキテクチャ設計
            - 実装ステップ
            - ベストプラクティス

            *例:* "Claude SDKでチャットボットを作るにはどうすればいい?"
            """)

        with st.expander("🔍 リサーチャー", expanded=(agent_choice == "リサーチャー")):
            st.markdown("""
            **トレンドリサーチャー**

            以下について最新情報を調査:
            - AIエージェントフレームワーク
            - 業界トレンド
            - 実世界のユースケース
            - ベストプラクティス

            *例:* "最新のAIエージェントフレームワークは?"
            """)

        st.divider()

        # Clear chat button
        if st.button("🗑️ チャット履歴をクリア"):
            st.session_state.messages = []
            st.rerun()

    # Main chat area
    st.header(f"💬 {agent_choice}との会話")

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input(f"{agent_choice}に質問してください..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)

        # Display agent response
        with st.chat_message("assistant"):
            # Select appropriate agent function
            if agent_choice == "ワークフロー":
                agent_func = run_workflow
            elif agent_choice == "アイデア生成":
                agent_func = generate_ideas
            elif agent_choice == "実装アドバイザー":
                agent_func = give_advice
            else:  # リサーチャー
                agent_func = research_topic

            # Stream response
            response = asyncio.run(stream_agent_response(agent_func, prompt))

            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": response})


if __name__ == "__main__":
    main()
