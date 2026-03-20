import streamlit as st
import anthropic

st.title("🎩 丁寧語変換ジェネレーター")
st.caption("ぶっきらぼうな言葉を丁寧に変換します")

text = st.text_area("変換したいテキストを入力してください", placeholder="例：それ違う。もっとちゃんとやって。")

level = st.radio("丁寧さレベル", ["丁寧", "ビジネス敬語", "超絶丁寧"])

level_desc = {
    "丁寧": "日常会話で使える自然な丁寧語に変換してください。",
    "ビジネス敬語": "ビジネスメールや職場で使える敬語に変換してください。",
    "超絶丁寧": "最高レベルの敬語・謙譲語を使い、恐れ入るほど丁寧な表現に変換してください。"
}

if st.button("変換する"):
    if text:
        with st.spinner("変換中..."):
            client = anthropic.Anthropic()
            prompt = f"""
以下のテキストを{level_desc[level]}
変換後のテキストだけを出力してください。余計な説明は不要です。

テキスト：{text}
"""
            message = client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=1024,
                messages=[{"role": "user", "content": prompt}]
            )
            st.session_state.result = message.content[0].text
    else:
        st.warning("テキストを入力してください")

if "result" in st.session_state:
    st.code(st.session_state.result, language=None, wrap_lines=True)

st.divider()
st.caption("※AIによる変換です。重要な場面では内容を必ずご確認ください。")
