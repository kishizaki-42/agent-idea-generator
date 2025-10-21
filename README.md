# 🤖 AI Agent Idea Generator

AI Agent Idea Generatorは、AIコンサルタントや開発者がAIエージェントの活用アイデアを発見し、実装方法を学ぶためのインタラクティブなアプリケーションです。

## 📋 概要

3つの専門エージェントが協力して、AIエージェント開発の学習をサポートします:

### 1. 💡 Generator (アイデア生成エージェント)
- **役割**: AIエージェントの活用アイデアを生成
- **機能**:
  - 業界・業務に応じたユースケース提案
  - 難易度レベル別のアイデア (初級/中級/上級)
  - 具体的な機能と期待効果の提示

**使用例**:
- "E コマース業界でのAIエージェント活用アイデアを教えて"
- "カスタマーサポートを改善するエージェントのアイデア"

### 2. 🎓 Advisor (実装アドバイザー)
- **役割**: 技術的な実装アドバイスを提供
- **機能**:
  - フレームワーク・技術スタックの推奨
  - 実装ステップの段階的説明
  - ベストプラクティスとコード例の提供

**使用例**:
- "チャットボットを作るには何のフレームワークを使えばいい?"
- "Claude Agent SDKで複数エージェントを連携させる方法"

### 3. 🔍 Researcher (リサーチエージェント)
- **役割**: 最新のAIエージェント情報を調査
- **機能**:
  - 最新フレームワークとツールの調査
  - 実例・成功事例の収集
  - トレンドとベストプラクティスの提供

**使用例**:
- "2025年のAIエージェントフレームワークのトレンドは?"
- "実際に導入されているエージェント事例を教えて"

## 🚀 セットアップ

### 前提条件

- Python 3.11以上
- Anthropic APIキー ([取得方法](https://console.anthropic.com/settings/keys))

### インストール手順

1. **環境変数の設定**

```bash
# .env.exampleを.envにコピー
cp .env.example .env

# .envファイルを編集してAPIキーを設定
# ANTHROPIC_API_KEY=your-actual-api-key-here
```

2. **依存関係のインストール**

このプロジェクトは親ディレクトリのuv環境を使用します:

```bash
# 親ディレクトリ(claude_agent_sdk/)から実行
cd ..
uv run streamlit run agent-idea-generator/app.py
```

または、個別にインストールする場合:

```bash
pip install -r requirements.txt
```

## 💻 使い方

### アプリケーションの起動

```bash
# 親ディレクトリから
uv run streamlit run agent-idea-generator/app.py

# または直接
streamlit run app.py
```

ブラウザが自動的に開き、`http://localhost:8501`でアプリケーションにアクセスできます。

### 基本的な使い方

1. **サイドバーでエージェントを選択**
   - Generator, Advisor, Researcherから選択

2. **チャット入力欄に質問を入力**
   - 選択したエージェントに応じて質問を入力

3. **リアルタイムで回答を取得**
   - エージェントがストリーミングで回答を返します

4. **会話履歴の管理**
   - エージェントを切り替えると履歴はクリアされます
   - "Clear Chat History"ボタンで手動クリア可能

## 📁 プロジェクト構造

```
agent-idea-generator/
├── app.py                  # Streamlitメインアプリケーション
├── agents/
│   ├── __init__.py        # エージェントモジュール
│   ├── generator.py       # アイデア生成エージェント
│   ├── advisor.py         # 実装アドバイザー
│   └── researcher.py      # リサーチエージェント
├── .env.example           # 環境変数テンプレート
├── .gitignore            # Git除外設定
├── requirements.txt      # Python依存関係
└── README.md            # このファイル
```

## 🛠️ 技術スタック

- **Claude Agent SDK** (0.1.0+): AIエージェントフレームワーク
- **Streamlit** (1.50.0+): WebUIフレームワーク
- **Python** (3.11+): プログラミング言語
- **python-dotenv**: 環境変数管理

## 📚 学習リソース

- [Claude Agent SDK Overview](https://docs.claude.com/en/api/agent-sdk/overview)
- [Python SDK Reference](https://docs.claude.com/en/api/agent-sdk/python)
- [Streamlit Documentation](https://docs.streamlit.io/)

## 💡 次のステップ

このアプリケーションを使って以下を学習できます:

1. **エージェントのカスタマイズ**
   - `agents/`内の各ファイルのシステムプロンプトを編集
   - 独自のエージェントを追加

2. **ツールの追加**
   - `@tool`デコレータでカスタムツールを作成
   - Web検索、データベースアクセスなどの機能追加

3. **UI/UXの改善**
   - Streamlitコンポーネントのカスタマイズ
   - レイアウトや見た目の調整

4. **エージェント間連携**
   - 複数エージェントの協調動作を実装
   - サブエージェントパターンの実践

## 🐛 トラブルシューティング

### APIキーエラー

```
❌ ANTHROPIC_API_KEY not found!
```

→ `.env`ファイルにAPIキーが正しく設定されているか確認してください。

### モジュールが見つからない

```
ModuleNotFoundError: No module named 'streamlit'
```

→ 依存関係が正しくインストールされているか確認してください:

```bash
uv run streamlit run app.py  # uv環境を使用
# または
pip install -r requirements.txt
```

### ポートが使用中

```
Port 8501 is already in use
```

→ 別のStreamlitアプリが起動している可能性があります。プロセスを終了するか、別のポートを指定:

```bash
streamlit run app.py --server.port 8502
```

## 📝 ライセンス

このプロジェクトは学習目的で作成されています。

## 🙋 サポート

質問や問題がある場合は、各エージェントに質問してみてください!
Advisorエージェントが技術的な問題解決をサポートします。

---

**Happy Learning! 🚀**
