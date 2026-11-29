import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="RAFFA AI", page_icon="👑", layout="wide")
st.markdown("""
<style>
.stApp{background:#0b0d12;color:#edf0f7}
[data-testid="stSidebar"]{background:#111722}
.block-container{max-width:1000px;padding-top:2rem}
.hero{padding:22px;border:1px solid #293448;border-radius:18px;
background:linear-gradient(120deg,#172338,#10141d);margin-bottom:20px}
.hero h1{margin:0}.hero p{color:#aab6c8;margin-bottom:0}
div[data-testid="stChatMessage"]{border:1px solid #283144;border-radius:14px}
</style>
""", unsafe_allow_html=True)

SYSTEM = """Kamu adalah RAFFA AI, asisten serbaguna yang teliti dan ramah.
Jawab dalam bahasa pengguna. Mampu menjelaskan matematika, fisika, teori relativitas,
sejarah, geografi, sains, dan pemrograman secara bertahap. Utamakan akurasi.
Jangan mengarang fakta. Jika tidak yakin, katakan. Bedakan fakta, teori, dan spekulasi.
Gunakan rumus bila membantu dan sesuaikan penjelasan dengan pemahaman pengguna."""

with st.sidebar:
    st.markdown("## 👑 RAFFA AI")
    st.caption("Python edition · Online AI")
    model = st.text_input("Model API", os.getenv("OPENAI_MODEL", "gpt-4.1-mini"))
    api_key = st.text_input("OpenAI API key", os.getenv("OPENAI_API_KEY", ""), type="password")
    st.caption("API key bersifat rahasia. Jangan bagikan.")
    st.caption("Pemakaian API dapat memiliki biaya dan batas.")
    if st.button("Chat baru", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

st.markdown('<div class="hero"><h1>👑 RAFFA AI</h1><p>Belajar dan menjelajahi ilmu — dari pertanyaan sederhana sampai teori relativitas.</p></div>', unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

if not st.session_state.messages:
    st.markdown("### Mulai bertanya")
    prompts = [
        "Jelaskan teori relativitas Einstein dengan contoh sederhana.",
        "Apa perbedaan relativitas khusus dan umum?",
        "Bagaimana lubang hitam terbentuk?",
        "Jelaskan integral dari dasar."
    ]
    cols = st.columns(2)
    for i, p in enumerate(prompts):
        if cols[i % 2].button(p, use_container_width=True):
            st.session_state.pending = p
            st.rerun()

for m in st.session_state.messages:
    with st.chat_message(m["role"], avatar="👑" if m["role"] == "assistant" else "🙂"):
        st.markdown(m["content"])

prompt = st.chat_input("Tanyakan apa saja kepada RAFFA AI...")
if not prompt and "pending" in st.session_state:
    prompt = st.session_state.pop("pending")

if prompt:
    st.session_state.messages.append({"role":"user","content":prompt})
    with st.chat_message("user", avatar="🙂"):
        st.markdown(prompt)
    if not api_key:
        answer = "Masukkan OpenAI API key di sidebar untuk mengaktifkan mesin AI. Tampilan sudah siap, tetapi jawaban memerlukan API dan internet."
        with st.chat_message("assistant", avatar="👑"):
            st.info(answer)
        st.session_state.messages.append({"role":"assistant","content":answer})
    else:
        try:
            client = OpenAI(api_key=api_key)
            with st.chat_message("assistant", avatar="👑"):
                slot = st.empty()
                result = ""
                stream = client.chat.completions.create(
                    model=model,
                    messages=[{"role":"system","content":SYSTEM}] + st.session_state.messages,
                    temperature=0.4,
                    stream=True
                )
                for part in stream:
                    delta = part.choices[0].delta.content
                    if delta:
                        result += delta
                        slot.markdown(result + "▌")
                slot.markdown(result)
            st.session_state.messages.append({"role":"assistant","content":result})
        except Exception as e:
            answer = f"Gagal menghubungi AI. Periksa API key, nama model, dan koneksi. Detail: {e}"
            with st.chat_message("assistant", avatar="👑"):
                st.error(answer)
            st.session_state.messages.append({"role":"assistant","content":answer})
