import streamlit as st
from controllers import file_controller
from visualization.graph_2d import preview
from visualization.graph_3d import build_figure


def _details(t, ctrl, nav):
    with st.container(border=True):
        st.markdown(f"#### Théorie n° {t['id']}  \n_créée {t.get('created', '?')} — modifiée {t.get('modified', '?')}_")
        st.markdown('**"W"** : ' + (", ".join(f"`{w}`" for w in t["W"]) or "∅"))
        st.markdown('**"D"** : ' + (", ".join(f"`{d['pre']} : {', '.join(d['just'])} / {d['cons']}`" for d in t["D"]) or "∅"))
        exts = t.get("extensions", [])
        st.markdown('**"extensions"** : ' + (f"{len(exts)} extension(s)" if exts else "non calculées"))
        for k, e in enumerate(exts, 1):
            st.markdown(f"- E{k} = Th({{{', '.join(e['formulas'])}}})")
        c1, c2 = st.columns(2)
        if c1.button("Ouvrir dans l'éditeur", key=f"open{t['id']}"):
            ctrl.load(t); nav.go("main"); st.rerun()
        if c2.button("Supprimer", key=f"del{t['id']}"):
            from storage import file_manager
            file_manager.delete_theory(t["id"]); st.session_state.selected = None; st.rerun()


def render(ctrl, nav):
    query = st.text_input("🔍 Rechercher (n°, variable, symbole, formule de W, de D ou d'une extension)")
    mode = st.radio("Mode de visualisation", ["2D", "3D"], horizontal=True)
    theories = file_controller.all_theories()
    found = file_controller.search(theories, query)
    if not theories:
        st.info("Aucune théorie sauvegardée."); return
    st.caption(f"{len(found)} théorie(s) trouvée(s) sur {len(theories)}.")
    sel = st.session_state.get("selected")
    by_id = {t["id"]: t for t in theories}

    if mode == "2D":
        with st.container(height=520):
            cols = st.columns(3)
            for k, t in enumerate(found):
                with cols[k % 3].container(border=True):
                    st.markdown(f"**Sauvegarde n° {t['id']}**")
                    st.markdown('"W" :\n' + preview(t["W"]))
                    st.markdown('"D" :\n' + preview(f"{d['pre']} : {','.join(d['just'])} / {d['cons']}" for d in t["D"]))
                    st.caption(f"{len(t.get('extensions', []))} extension(s)")
                    if st.button("Détails", key=f"sel{t['id']}"):
                        st.session_state.selected = t["id"]; st.rerun()
    else:
        ids = [t["id"] for t in found] or list(by_id)
        st.plotly_chart(build_figure(theories, highlighted={t["id"] for t in found} if query.strip() else (), selected=sel),
                        use_container_width=True)
        st.caption("Rotation : glisser · Zoom : molette · Survol : numéro de sauvegarde. "
                   "Les liens entre nœuds sont aléatoires et purement décoratifs (aucune relation logique).")
        choice = st.selectbox("Afficher la carte du nœud n°", ids, index=ids.index(sel) if sel in ids else 0)
        if choice != sel:
            st.session_state.selected = choice; sel = choice
    if sel in by_id:
        _details(by_id[sel], ctrl, nav)
