import streamlit as st
import subprocess

comp = subprocess.run(["g++", "app.cpp", "-o", "yunus_bin"], capture_output=True, text=True)

if comp.returncode != 0:
    st.code(comp.stderr)
else:
    if "vals" not in st.session_state:
        st.session_state.vals = []

    sent = "\n".join(str(x) for x in st.session_state.vals) + ("\n" if st.session_state.vals else "")
    proc = subprocess.Popen(["./yunus_bin"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        out, _ = proc.communicate(input=sent, timeout=1)
        finished = True
    except subprocess.TimeoutExpired:
        proc.kill()
        out, _ = proc.communicate()
        finished = False

    lines = [l for l in out.splitlines() if l.strip()]

    if not finished:
        if len(lines) > 1:
            st.title(lines[0])
            for line in lines[1:-1]:
                st.write(line)
        prompt_label = lines[-1] if lines else ">"
        val = st.number_input(prompt_label, value=0.0, step=1.0, key=f"in_{len(st.session_state.vals)}")
        if st.button("OK", key=f"btn_{len(st.session_state.vals)}"):
            st.session_state.vals.append(val)
            st.rerun()
    else:
        if lines:
            st.title(lines[0])
            for line in lines[1:]:
                st.write(line)
        if st.button("↻", key="rst"):
            st.session_state.vals = []
            st.rerun()
