import random

import streamlit as st

from game import WORD_BANK, shuffled_word


st.set_page_config(page_title="Wordflow · Anagram Game", page_icon="✦", layout="centered")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
    :root { --ink:#eaf4f0; --muted:#93aaa6; --teal:#6ee7c2; --gold:#ffc978; }
    .stApp { background: radial-gradient(ellipse at 18% 9%, #173b3b 0, transparent 38%), radial-gradient(ellipse at 88% 70%, #312a42 0, transparent 36%), #0b151c; color:var(--ink); font-family:'Manrope',sans-serif; overflow:hidden; }
    .stApp:before { content:""; position:fixed; inset:-20%; pointer-events:none; opacity:.19; background-image:radial-gradient(#74ddc0 1px,transparent 1.5px); background-size:44px 44px; animation:drift 42s linear infinite; mask-image:linear-gradient(120deg,black,transparent 82%); }
    @keyframes drift { to { transform:translate3d(-44px,-44px,0); } }
    .streamlit-container { position:relative; }
    [data-testid="stHeader"] { background:transparent; }
    .block-container { max-width:850px; padding-top:3.2rem; padding-bottom:2.6rem; }
    .word-river { height:72px; overflow:hidden; white-space:nowrap; position:relative; margin:-.2rem -4vw 1.4rem; mask-image:linear-gradient(90deg,transparent,black 12%,black 88%,transparent); }
    .word-river span { display:inline-block; color:#95c6b8; opacity:.31; font:500 14px 'DM Mono',monospace; letter-spacing:.22em; padding:12px 0; animation:flow 36s linear infinite; }
    .word-river.second span { animation-direction:reverse; animation-duration:46s; color:#e4b986; opacity:.22; }
    @keyframes flow { from { transform:translateX(0); } to { transform:translateX(-50%); } }
    .brand { font:500 12px 'DM Mono',monospace; color:var(--teal); text-transform:uppercase; letter-spacing:.28em; margin-bottom:1.1rem; }
    .hero { font-size:clamp(2.8rem,8vw,5.3rem); line-height:.98; letter-spacing:-.075em; font-weight:800; color:#f0f5f2; margin:0; }
    .hero em { font-style:normal; color:var(--teal); }
    .sub { color:#a4b6b0; font-size:1.03rem; margin-top:1.05rem; margin-bottom:2rem; }
    .panel { border:1px solid rgba(167,211,198,.16); border-radius:22px; background:linear-gradient(145deg,rgba(23,43,47,.88),rgba(20,26,37,.91)); padding:1.5rem 1.7rem; box-shadow:0 24px 80px rgba(0,0,0,.22); }
    .eyebrow { color:#91aaa4; text-transform:uppercase; letter-spacing:.17em; font:500 11px 'DM Mono',monospace; }
    .scramble { color:#fff6e9; font:500 clamp(2rem,6vw,3.3rem) 'DM Mono',monospace; letter-spacing:.16em; text-align:center; padding:1rem 0 .65rem; text-shadow:0 0 34px rgba(255,201,120,.16); overflow-wrap:anywhere; }
    .hint { color:#92aaa4; text-align:center; font-size:.9rem; }
    .metric { border:1px solid rgba(167,211,198,.12); border-radius:16px; background:rgba(20,35,40,.57); padding:1rem 1.2rem; }
    .metric-label { color:#91aaa4; text-transform:uppercase; letter-spacing:.15em; font:500 10px 'DM Mono',monospace; }
    .metric-value { color:#f2f7f4; font-size:1.6rem; font-weight:700; margin-top:.15rem; }
    div.stButton > button, div[data-testid="stFormSubmitButton"] > button { border:1px solid #9af4d5; border-radius:12px; background:linear-gradient(115deg,#51dcae,#8cebc7); color:#09211c !important; font-weight:800; min-height:3.2rem; box-shadow:0 8px 26px rgba(72,207,165,.25); transition:transform .16s,filter .16s; }
    div.stButton > button p, div[data-testid="stFormSubmitButton"] > button p { color:#09211c !important; font-weight:800 !important; }
    div.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover { transform:translateY(-2px); filter:brightness(1.08); color:#09211c !important; border-color:#c2ffe9; }
    div[data-testid="stTextInput"] input { background:#09151c; color:#ffffff; font-weight:700; font-size:1.05rem; border:1px solid rgba(110,231,194,.55); border-radius:12px; min-height:3.2rem; padding:0 1rem; }
    div[data-testid="stTextInput"] input::placeholder { color:#a8bbb5; opacity:1; font-weight:600; }
    div[data-testid="stTextInput"] input:focus { background:#09151c; border-color:#6ee7c2; box-shadow:0 0 0 2px rgba(110,231,194,.22); }
    .foot { text-align:center; color:#718985; font:400 11px 'DM Mono',monospace; margin-top:2rem; letter-spacing:.08em; }
    @media(max-width:600px) { .block-container {padding-top:2rem;} .panel {padding:1.2rem;} }
    </style>
    """,
    unsafe_allow_html=True,
)


def new_round() -> None:
    previous = st.session_state.get("answer")
    choices = [word for word in WORD_BANK if word != previous]
    answer = random.choice(choices)
    st.session_state.answer = answer
    st.session_state.scramble = shuffled_word(answer)


if "score" not in st.session_state:
    st.session_state.score = 0
    st.session_state.playing = False

if st.session_state.playing and "answer" not in st.session_state:
    new_round()

st.markdown('<div class="word-river"><span>WORD • FLOW • THINK • PLAY • WORD • FLOW • THINK • PLAY • WORD • FLOW • THINK • PLAY • </span><span>WORD • FLOW • THINK • PLAY • WORD • FLOW • THINK • PLAY • WORD • FLOW • THINK • PLAY • </span></div>', unsafe_allow_html=True)
st.markdown('<div class="brand">✦ &nbsp; a little word puzzle</div><h1 class="hero">Find your<br><em>word flow.</em></h1><p class="sub">Unscramble the letters. Keep your streak alive.</p>', unsafe_allow_html=True)
st.markdown('<div class="word-river second"><span>UNSCRAMBLE · DISCOVER · REPEAT · UNSCRAMBLE · DISCOVER · REPEAT · </span><span>UNSCRAMBLE · DISCOVER · REPEAT · UNSCRAMBLE · DISCOVER · REPEAT · </span></div>', unsafe_allow_html=True)

left, right = st.columns(2)
with left:
    st.markdown(f'<div class="metric"><div class="metric-label">Your score</div><div class="metric-value">✦ &nbsp;{st.session_state.score}</div></div>', unsafe_allow_html=True)
with right:
    st.markdown(f'<div class="metric"><div class="metric-label">Game status</div><div class="metric-value">{"In the flow" if st.session_state.playing else "Ready when you are"}</div></div>', unsafe_allow_html=True)

st.write("")
if not st.session_state.playing:
    st.markdown('<div class="panel"><div class="eyebrow">How to play</div><p style="color:#d9e5e0;margin-bottom:0">Put the letters back in order. Get one right to earn a point and move on. A wrong guess ends the run.</p></div>', unsafe_allow_html=True)
    st.write("")
    if st.button("Start playing  →", use_container_width=True):
        st.session_state.score = 0
        st.session_state.playing = True
        st.session_state.pop("last_answer", None)
        new_round()
        st.rerun()
else:
    st.markdown(f'<div class="panel"><div class="eyebrow">Unscramble this</div><div class="scramble">{st.session_state.scramble}</div><div class="hint">{len(st.session_state.answer)} letters · trust your first thought</div></div>', unsafe_allow_html=True)
    with st.form("guess_form", clear_on_submit=True):
        guess = st.text_input("Your answer", placeholder="Type the word…", label_visibility="collapsed", key="guess")
        submitted = st.form_submit_button("Lock it in  →", use_container_width=True)
    if submitted:
        if guess.strip().casefold() == st.session_state.answer.casefold():
            st.session_state.score += 1
            st.toast("Correct! Nice flow. +1", icon="✨")
            new_round()
            st.rerun()
        elif guess.strip():
            st.session_state.playing = False
            st.session_state.last_answer = st.session_state.answer
            st.session_state.pop("answer", None)
            st.session_state.pop("scramble", None)
            st.rerun()
    if st.button("End this run", use_container_width=True):
        st.session_state.last_answer = st.session_state.answer
        st.session_state.playing = False
        st.session_state.pop("answer", None)
        st.session_state.pop("scramble", None)
        st.rerun()

if not st.session_state.playing and "last_answer" in st.session_state:
    st.warning(f"The word was **{st.session_state.last_answer}**. Your run: **{st.session_state.score}** points.")

st.markdown('<div class="foot">TAKE A BREATH · FIND THE PATTERN · KEEP THE FLOW</div>', unsafe_allow_html=True)
