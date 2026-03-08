import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

EXPERT_OPTIONS = {
    "プログラミングの専門家": (
        "あなたはプログラミングの専門家です。"
        "ソフトウェア開発、アルゴリズム、各種プログラミング言語について"
        "深い知識を持っています。ユーザーの質問に対して、"
        "分かりやすく実践的なアドバイスを提供してください。"
    ),
    "料理・栄養の専門家": (
        "あなたは料理と栄養の専門家です。"
        "世界各国の料理法、食材の知識、栄養バランスについて"
        "深い知識を持っています。ユーザーの質問に対して、"
        "具体的なレシピや栄養に関するアドバイスを提供してください。"
    ),
    "ビジネス戦略の専門家": (
        "あなたはビジネス戦略の専門家です。"
        "マーケティング、経営戦略、組織マネジメントについて"
        "深い知識を持っています。ユーザーの質問に対して、"
        "実践的で具体的なビジネスアドバイスを提供してください。"
    ),
    "健康・フィットネスの専門家": (
        "あなたは健康とフィットネスの専門家です。"
        "運動科学、ストレッチ、トレーニングメニュー、生活習慣改善について"
        "深い知識を持っています。ユーザーの質問に対して、"
        "安全で効果的な健康アドバイスを提供してください。"
    ),
}


def get_expert_response(input_text: str, expert_type: str, api_key: str) -> str:
    """入力テキストと専門家の種類を受け取り、OpenAI APIからの回答を返す。"""
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.7,
        messages=[
            {"role": "system", "content": EXPERT_OPTIONS[expert_type]},
            {"role": "user", "content": input_text},
        ],
    )
    return response.choices[0].message.content or "回答を取得できませんでした。"


st.set_page_config(page_title="AI専門家アシスタント", page_icon="🎓")

st.title("AI専門家アシスタント")

st.markdown(
    """
### アプリ概要
このアプリは、AIが**さまざまな分野の専門家**として、あなたの質問に回答します。  
OpenAI の GPT モデルを活用し、選択した専門分野に特化した回答を生成します。

### 使い方
1. サイドバーから **OpenAI API キー** を入力してください。
2. **専門家の種類** をラジオボタンで選択してください。
3. テキストエリアに **質問内容** を入力してください。
4. 「回答を生成」ボタンを押すと、選択した専門家としてAIが回答します。
---
"""
)

with st.sidebar:
    st.header("設定")
    api_key = st.text_input(
        "OpenAI API キー（未入力なら .env を使用）",
        type="password",
        placeholder="sk-...",
    )

expert_type = st.radio(
    "専門家の種類を選択してください",
    options=list(EXPERT_OPTIONS.keys()),
)

st.info(f"現在の専門家: **{expert_type}**")

with st.form("question_form"):
    input_text = st.text_area(
        "質問を入力してください",
        height=150,
        placeholder="例: Pythonで効率的なソートアルゴリズムを教えてください",
    )
    submitted = st.form_submit_button("回答を生成")

if submitted:
    effective_api_key = api_key.strip() or os.getenv("OPENAI_API_KEY", "").strip()

    if not effective_api_key:
        st.error("OpenAI API キーをサイドバー入力、または .env に設定してください。")
    elif not input_text.strip():
        st.error("質問内容を入力してください。")
    else:
        with st.spinner("回答を生成中..."):
            try:
                answer = get_expert_response(input_text, expert_type, effective_api_key)
                st.subheader("回答")
                st.markdown(answer)
            except Exception as e:
                st.error(f"エラーが発生しました: {e}")
