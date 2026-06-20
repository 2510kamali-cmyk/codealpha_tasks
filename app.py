import streamlit as st
from translator import translate_text
from languages import LANGUAGE_CODES
st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 AI Language Translator")

st.markdown("### Translate text into multiple languages")

st.divider()

text = st.text_area(
    "Enter Text",
    placeholder="Type your text here...",
    height=180
)

languages = list(LANGUAGE_CODES.keys())

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox("Source Language", languages)

with col2:
    target = st.selectbox("Target Language", languages, index=1)

if st.button("🔄 Translate", use_container_width=True):

    if text.strip() == "":
        st.warning("Please enter some text.")
    else:

        with st.spinner("Translating..."):

            translated = translate_text(
                text,
                LANGUAGE_CODES[source],
                LANGUAGE_CODES[target]
            )

        st.subheader("Translated Text")

        st.success(translated)