import streamlit as st



def render_menu(ctrl, nav):
    left, title, right = st.columns([3.4, 4, 2.6])

    with left.container(key="menubar"):          # <- la clé active le style CSS
        m = st.columns([0.6, 1, 1.3, 1])
        if m[0].button(":material/home:", help="Page principale",
                       disabled=nav.current == "main", use_container_width=True):
            nav.go("main"); st.rerun()
        if m[1].button("Open", use_container_width=True):
            nav.go("saved"); st.rerun()
        if m[2].button("Sauvegarde", use_container_width=True):
            ok, msg = ctrl.save()
            st.session_state.flash = ("success" if ok else "error", msg); st.rerun()
        if m[3].button("Guide", use_container_width=True):
            nav.go("guide"); st.rerun()

   
    with right.container():
        n = st.columns(3)
        if n[0].button("←", disabled=not nav.can_back(), use_container_width=True):
            nav.back(); st.rerun()
        if n[1].button("→", disabled=not nav.can_forward(), use_container_width=True):
            nav.forward(); st.rerun()
        if n[2].button("Exit", use_container_width=True):
            if ctrl.dirty:
                st.session_state.confirm_exit = True
            else:
                st.session_state.exited = True
            st.rerun()

    if "flash" in st.session_state:
        kind, msg = st.session_state.pop("flash")
        getattr(st, kind)(msg)
    if st.session_state.get("confirm_exit"):
        st.warning("Des modifications ne sont pas sauvegardées.")
        a, b, d = st.columns(3)
        if a.button("Sauvegarder et quitter"):
            ok, msg = ctrl.save()
            if ok:
                st.session_state.exited, st.session_state.confirm_exit = True, False
            else:
                st.session_state.flash = ("error", msg); st.session_state.confirm_exit = False
            st.rerun()
        if b.button("Quitter sans sauvegarder"):
            st.session_state.exited, st.session_state.confirm_exit = True, False; st.rerun()
        if d.button("Rester"):
            st.session_state.confirm_exit = False; st.rerun()
