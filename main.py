
import streamlit as st

from controllers.theory_controller import TheoryController
from controllers.navigation_controller import Navigation

from views import main_window, theory_editor, saved_theories, guide

from animated_background import animated_background


# ==================================================
# 1. CONFIGURATION DE LA PAGE
# ==================================================

st.set_page_config(
    page_title="Logique des défauts",
    layout="wide"
)


# ==================================================
# 2. CSS - FUTURISTIC DARK THEME
# ==================================================

st.markdown("""
<style>

/* ================================================
   BACKGROUND PRINCIPAL
================================================ */

.stApp {
    background: linear-gradient(
        135deg,
        #020817 0%,
        #071b32 50%,
        #000000 100%
    ) !important;

    color: #e0f7ff;
}

/* Contenu principal */

[data-testid="stAppViewContainer"] {
    background: transparent !important;
}

/* Container */

[data-testid="stMain"] {
    background: transparent !important;
}

/* ================================================
   SIDEBAR
================================================ */

[data-testid="stSidebar"] {
    background: rgba(2, 12, 25, 0.90) !important;

    backdrop-filter: blur(15px);

    border-right: 1px solid rgba(0, 200, 255, 0.25);
}

/* ================================================
   TEXTES
================================================ */

h1, h2, h3, h4, h5, h6 {
    color: #00d9ff !important;
}

label,
li,
.stMarkdown p {
    color: #e0f7ff !important;
}

/* ================================================
   BOUTONS
================================================ */

.stButton button,
.stFormSubmitButton button {

    background: rgba(0, 170, 255, 0.12) !important;

    color: #ffffff !important;

    border: 1px solid #00aaff !important;

    border-radius: 10px;

    transition: all 0.3s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover {

    background: rgba(0, 170, 255, 0.30) !important;

    border-color: #00d9ff !important;

    box-shadow: 0 0 15px #008cff;

    transform: translateY(-2px);
}

.stButton button p,
.stFormSubmitButton button p {
    color: #ffffff !important;
}

/* ================================================
   MENU BAR
================================================ */

.st-key-menubar {

    background: rgba(0, 170, 255, 0.08);

    border: 1px solid rgba(0, 200, 255, 0.2);

    border-radius: 999px;

    padding: 2px 8px;

    backdrop-filter: blur(12px);
}

.st-key-menubar .stButton button {

    background: transparent !important;

    border: none !important;

    box-shadow: none !important;

    border-radius: 999px;
}

.st-key-menubar .stButton button:hover {

    background: rgba(0, 200, 255, 0.20) !important;
}

.st-key-menubar .stButton button p {

    color: #00d9ff !important;

    font-weight: 600;
}

/* ================================================
   CHAMPS DE SAISIE
================================================ */

.stTextInput input,
.stTextArea textarea {

    background: #101d30 !important;

    color: #ffffff !important;

    border: 1px solid #087fa8 !important;

    border-radius: 8px;
}

.stTextInput input:focus,
.stTextArea textarea:focus {

    border-color: #00d9ff !important;

    box-shadow: 0 0 10px rgba(0, 217, 255, 0.3);
}

/* Placeholder */

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {

    color: #8da9bd !important;
}

/* ================================================
   BLOCS DE CODE
================================================ */

.stMarkdown code,
[data-testid="stCode"] pre,
[data-testid="stCode"] code {

    background: #e8eef5 !important;

    color: #1c2733 !important;

    border-radius: 6px;
}

[data-testid="stCode"] * {
    color: #1c2733 !important;
}

/* ================================================
   CARTES ET CONTENEURS
================================================ */

[data-testid="stVerticalBlockBorderWrapper"] {

    background: rgba(5, 20, 40, 0.45);

    border: 1px solid rgba(0, 170, 255, 0.15);

    border-radius: 12px;

    backdrop-filter: blur(10px);
}

/* ================================================
   SELECTBOX
================================================ */

.stSelectbox div[data-baseweb="select"] > div {

    background: #101d30 !important;

    color: white !important;

    border-color: #087fa8 !important;
}

/* ================================================
   SCROLLBAR
================================================ */

::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: #020817;
}

::-webkit-scrollbar-thumb {
    background: #087fa8;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #00d9ff;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. BACKGROUND ANIMÉ
# ==================================================

animated_background()


# ==================================================
# 4. INITIALISATION MVC
# ==================================================

if "ctrl" not in st.session_state:

    st.session_state.ctrl = TheoryController()

    st.session_state.nav = Navigation()


ctrl = st.session_state.ctrl
nav = st.session_state.nav


# ==================================================
# 5. GESTION DE LA FERMETURE
# ==================================================

if st.session_state.get("exited"):

    st.success(
        "Application fermée. "
        "Vous pouvez fermer cet onglet "
        "(arrêtez le serveur avec Ctrl+C)."
    )

    st.stop()


# ==================================================
# 6. AFFICHAGE DU MENU
# ==================================================

main_window.render_menu(ctrl, nav)


# ==================================================
# 7. NAVIGATION ENTRE LES VUES
# ==================================================

pages = {
    "main": theory_editor.render,
    "saved": saved_theories.render,
    "guide": guide.render
}

pages[nav.current](ctrl, nav)
