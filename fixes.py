import streamlit as st
import streamlit.components.v1 as components

CSS = """<style>
html[data-theme='light'] .tbl th,
html[data-theme='light'] .st-key-inputs_card .st-key-hdr_row { background: #1f4a3b; color: #ffffff; }
html[data-theme='light'] .st-key-hdr_row p,
html[data-theme='light'] .st-key-hdr_row .hdr { color: #ffffff !important; }

.card { animation: none !important; touch-action: pan-y; user-select: none;
        transition: transform .2s ease, box-shadow .2s ease; }
.card.held { transform: translate(var(--dx, 0px), -8px) scale(1.04); z-index: 5; cursor: grabbing;
             box-shadow: 0 12px 24px rgba(0,0,0,.18); transition: box-shadow .2s ease; }

[data-testid="stSidebar"] [data-testid="stSelectbox"] [role="group"] {
  background: var(--field) !important; border-radius: 10px; }
[data-testid="stSidebar"] [data-testid="stSelectbox"] [role="group"] * {
  background-color: transparent !important; color: var(--field-text) !important; }
</style>"""

JS = """<script>
const doc = window.parent.document;
let held = null, startX = 0;
function drop() {
  if (!held) return;
  held.classList.remove('held');
  held.style.removeProperty('--dx');
  held = null;
}
doc.onpointerdown = (e) => {
  const card = e.target.closest('.card');
  if (!card || e.button !== 0) return;
  held = card;
  startX = e.clientX;
  card.classList.add('held');
  card.setPointerCapture(e.pointerId);
};
doc.onpointermove = (e) => {
  if (!held) return;
  const dx = Math.max(-30, Math.min(30, e.clientX - startX));
  held.style.setProperty('--dx', dx + 'px');
};
doc.onpointerup = drop;
doc.onpointercancel = drop;
</script>"""


def apply():
    st.markdown(CSS, unsafe_allow_html=True)
    if hasattr(st, "iframe"):
        st.iframe(JS, height=1)
    else:
        components.html(JS, height=0)
