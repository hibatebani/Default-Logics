import streamlit as st

# Doit correspondre EXACTEMENT à ce que models/formula.py reconnaît.
SYMBOLS = [
    ("P, Q, R, A, B, p, q…", "Variables propositionnelles (lettres, chiffres et _ ; commence par une lettre)"),
    ("~", "Négation (« non »)"),
    ("&", "Conjonction (« et »)"),
    ("|", "Disjonction (« ou »)"),
    ("->", "Implication (« si … alors … »)"),
    ("<->", "Équivalence (« si et seulement si »)"),
    ("True", "Vrai"),
    ("False", "Faux (contradiction)"),
    ("( )", "Parenthèses. Priorité : ~ > & > | > -> > <->"),
]


def render(ctrl, nav):
    st.subheader("Guide des symboles")
    for s, m in SYMBOLS:
        st.markdown(f"- `{s}` : {m}")
    st.caption("forall, in, not in et subseteq ne sont pas encore pris en charge par le parseur : ils ne sont donc pas listés.")
    st.markdown("**Défaut** : `prérequis : justification1, justification2 / conséquent` — prérequis vide = `True`.")
