# ⌨️ TextCorrector

A simple Streamlit app that fixes text typed with the wrong keyboard layout (**Czech QWERTZ** ↔ **English QWERTY**).

Ever started typing in Czech only to realize your OS was still on the English layout? Paste your text here and get the corrected version instantly.

## Quick start

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project structure

```
TextCorrector/
├── app.py                # Streamlit UI
├── src/
│   ├── __init__.py
│   └── layout_map.py     # Character mapping & convert()
├── requirements.txt
└── README.md
```
