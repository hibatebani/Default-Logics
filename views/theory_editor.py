import streamlit as st
from models.default import classify
from storage import file_manager


def _msg(res):
    ok, msg = res
    (st.success if ok else st.error)(msg)


def render(ctrl, nav):
    if file_manager.load_draft() and not ctrl.W and not ctrl.D and not st.session_state.get("draft_dismissed"):
        st.info("Un brouillon (sauvegarde automatique) a été trouvé.")
        a, b, _ = st.columns([1, 1, 4])
        if a.button("Restaurer"):
            ctrl.restore_draft(); st.rerun()
        if b.button("Ignorer"):
            st.session_state.draft_dismissed = True; st.rerun()
    if ctrl.autosave_error:
        st.warning(f"Sauvegarde automatique impossible : {ctrl.autosave_error}")

    left, right = st.columns(2)
    with left:
        st.markdown("### World W")
        with st.form("form_w", clear_on_submit=True):
            txt = st.text_area("Formules (une par ligne ou séparées par « ; »)", height=90, placeholder="p\np -> q\nq & r")
            add = st.form_submit_button("Ajouter formule")
        if add:
            _msg(ctrl.add_formulas(txt))
        c1, c2 = st.columns(2)
        if c1.button("Annuler", key="undo_w", help="Annule la dernière action"):
            ctrl.undo(); st.rerun()
        if c2.button("Rétablir", key="redo_w"):
            ctrl.redo(); st.rerun()
        for i, w in enumerate(ctrl.W):
            a, b = st.columns([6, 1])
            a.code(w, language=None)
            if b.button("✕", key=f"dw{i}"):
                ctrl.remove_formula(i); st.rerun()
        st.markdown("**Mode de raisonnement**")
        mode = st.radio("Mode", ["Skeptical", "Credulous"], horizontal=True, label_visibility="collapsed")

    with right:
        st.markdown("### Default D")
        with st.form("form_d", clear_on_submit=True):
            pre = st.text_input("Prérequis", placeholder="")
            just = st.text_input("Justifications (séparées par des virgules)")
            cons = st.text_input("Conséquent")
            add = st.form_submit_button("Ajouter défaut")
        if add:
            _msg(ctrl.add_default(pre, just, cons))
        c1, c2, c3 = st.columns(3)
        if c1.button("Annuler", key="undo_d", help="Annule la dernière action"):
            ctrl.undo(); st.rerun()
        if c2.button("Rétablir", key="redo_d"):
            ctrl.redo(); st.rerun()
        if c3.button("Types de défauts"):
            st.session_state.show_types = not st.session_state.get("show_types", False)
        for i, d in enumerate(ctrl.D):
            a, b = st.columns([6, 1])
            a.code(str(d) + (f"   [{classify(d)}]" if st.session_state.get("show_types") else ""), language=None)
            if b.button("✕", key=f"dd{i}"):
                ctrl.remove_default(i); st.rerun()

    st.markdown("### Résultats")
    q = st.text_input("Formule à tester (conséquence)", key="query")
    c1, c2, c3 = st.columns([1, 1, 4])
    if c1.button("Calculer les extensions"):
        _msg(ctrl.compute())
    if c2.button("Tester") and q.strip():
        _msg(ctrl.query(mode, q.strip()))
    if ctrl.extensions is not None:
        st.write(f"**Nombre d'extensions : {len(ctrl.extensions)}**")
        for k, e in enumerate(ctrl.extensions, 1):
            gen = ", ".join(str(ctrl.D[i]) for i in e["generating"] if i < len(ctrl.D)) or "aucun"
            body = "inconsistante (toutes les formules)" if not e["consistent"] else "Th({" + ", ".join(e["formulas"]) + "})"
            st.markdown(f"**E{k}** = {body}  \nDéfauts générateurs : {gen}")
    if st.button("Nouvelle théorie"):
        if ctrl.dirty:
            st.error("Modifications non sauvegardées : utilisez Sauvegarde d'abord.")
        else:
            ctrl.new(); st.rerun()
