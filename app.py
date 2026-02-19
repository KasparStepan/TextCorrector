"""
TextCorrector – Czech keyboard layout fixer.

A tiny Streamlit app that converts text typed on an English (QWERTY) layout
into the characters a Czech (QWERTZ) layout would have produced and vice-versa.

Run with:
    streamlit run app.py
"""

import streamlit as st
import streamlit.components.v1 as components

from src.layout_map import EN_TO_CZ, CZ_TO_EN, convert

# ── Page config ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="TextCorrector – CZ ↔ EN Layout",
    page_icon="⌨️",
    layout="centered",
)

# ── Auto-submit textarea on every keystroke (debounced) ─────────────────────
components.html(
    """
    <script>
    const doc = window.parent.document;
    function attachAutoSubmit() {
        doc.querySelectorAll('textarea').forEach(function(el) {
            if (el.dataset.autosubmit) return;
            el.dataset.autosubmit = 'true';
            let timer;
            el.addEventListener('input', function() {
                clearTimeout(timer);
                timer = setTimeout(function() {
                    el.dispatchEvent(new KeyboardEvent('keydown', {
                        key: 'Enter', code: 'Enter', keyCode: 13,
                        ctrlKey: true, bubbles: true
                    }));
                }, 500);
            });
        });
    }
    attachAutoSubmit();
    new MutationObserver(attachAutoSubmit).observe(doc.body, {childList: true, subtree: true});
    </script>
    """,
    height=0,
)

# ── Header ──────────────────────────────────────────────────────────────────
st.title("⌨️ TextCorrector")
st.caption("Fix text typed with the wrong keyboard layout (CZ ↔ EN)")

# ── Direction selector ──────────────────────────────────────────────────────
direction = st.radio(
    "Conversion direction",
    options=["EN → CZ (typed English, wanted Czech)", "CZ → EN (typed Czech, wanted English)"],
    horizontal=True,
)

# ── Input & live output ─────────────────────────────────────────────────────
input_text = st.text_area(
    "Paste or type your text here",
    height=200,
    placeholder="e.g.  pr2li3 4lut9 kon2k  →  přeliš čluťý koněk",
)

if input_text:
    mapping = EN_TO_CZ if direction.startswith("EN") else CZ_TO_EN
    result = convert(input_text, mapping)

    st.subheader("Result (live)")
    st.code(result, language=None)
