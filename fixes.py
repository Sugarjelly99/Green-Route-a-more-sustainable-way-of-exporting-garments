import streamlit as st

CSS = """<style>
html[data-theme='light'] .tbl th,
html[data-theme='light'] .st-key-inputs_card .st-key-hdr_row { background: #1f4a3b; color: #ffffff; }
html[data-theme='light'] .st-key-hdr_row p,
html[data-theme='light'] .st-key-hdr_row .hdr { color: #ffffff !important; }

/* Cards: no wobble or sideways drag; they just pop up while pressed */
.card { animation: none !important; user-select: none;
        transition: transform .18s ease, box-shadow .18s ease; }
.card:active, .card.held { transform: translateY(-6px) scale(1.03); z-index: 5;
                           box-shadow: 0 12px 24px rgba(0,0,0,.18); }

/* Light mode: dark green cards with white text */
html[data-theme='light'] .card.hl { background: #1f4a3b; border-color: #1f4a3b; }
html[data-theme='light'] .card.hl::after { border-color: rgba(255,255,255,.10); }
html[data-theme='light'] .card .lab,
html[data-theme='light'] .card .val,
html[data-theme='light'] .card .num { color: #ffffff; }
html[data-theme='light'] .card .unit,
html[data-theme='light'] .card .sub,
html[data-theme='light'] .card .note { color: #dcfce7; }
html[data-theme='light'] .card .dot { box-shadow: 0 0 0 1.5px rgba(255,255,255,.9); }

[data-testid="stSidebar"] [data-testid="stSelectbox"] [role="group"] {
  background: var(--field) !important; border-radius: 10px; }
[data-testid="stSidebar"] [data-testid="stSelectbox"] [role="group"] * {
  background-color: transparent !important; color: var(--field-text) !important; }
</style>"""




def apply():
    st.markdown(CSS, unsafe_allow_html=True)
