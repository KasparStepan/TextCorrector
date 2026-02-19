"""
Keyboard layout mapping: English QWERTY -> Czech QWERTZ.

Maps each character produced by a physical key press on an English (US QWERTY)
layout to the character that the same physical key would produce on a Czech
(QWERTZ) layout.
"""

# fmt: off

# English QWERTY -> Czech QWERTZ (same physical key position)
EN_TO_CZ: dict[str, str] = {
    # ── Number row (unshifted) ──────────────────────────────────────────
    "`": ";",
    "1": "+",
    "2": "ě",
    "3": "š",
    "4": "č",
    "5": "ř",
    "6": "ž",
    "7": "ý",
    "8": "á",
    "9": "í",
    "0": "é",
    "-": "=",
    "=": "´",

    # ── Number row (shifted) ────────────────────────────────────────────
    "~": "°",
    "!": "1",
    "@": "2",
    "#": "3",
    "$": "4",
    "%": "5",
    "^": "6",
    "&": "7",
    "*": "8",
    "(": "9",
    ")": "0",
    "_": "%",
    "+": "ˇ",

    # ── Top letter row (unshifted) ──────────────────────────────────────
    # q, w, e, r, t  ->  same
    "y": "z",
    # u, i, o, p  ->  same
    "[": "ú",
    "]": ")",
    "\\": "¨",

    # ── Top letter row (shifted) ────────────────────────────────────────
    "Y": "Z",
    "{": "/",
    "}": "(",
    "|": "'",

    # ── Home row (unshifted) ────────────────────────────────────────────
    # a, s, d, f, g, h, j, k, l  ->  same
    ";": "ů",
    "'": "§",

    # ── Home row (shifted) ──────────────────────────────────────────────
    ":": "\"",
    "\"": "!",

    # ── Bottom row (unshifted) ──────────────────────────────────────────
    "z": "y",
    # x, c, v, b, n, m  ->  same
    # ","  ->  ","   (same)
    # "."  ->  "."   (same)
    "/": "-",

    # ── Bottom row (shifted) ────────────────────────────────────────────
    "Z": "Y",
    "<": "?",
    ">": ":",
    "?": "_",
}

# fmt: on

# Reverse mapping: Czech QWERTZ -> English QWERTY
CZ_TO_EN: dict[str, str] = {v: k for k, v in EN_TO_CZ.items()}


def convert(text: str, mapping: dict[str, str]) -> str:
    """Convert *text* character-by-character using the given mapping.

    Characters not present in the mapping are kept as-is.
    """
    return "".join(mapping.get(ch, ch) for ch in text)
