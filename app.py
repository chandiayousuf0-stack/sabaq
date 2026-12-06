import streamlit as st
import subprocess

st.set_page_config(page_title="Yunus Shop C++ POS", page_icon="🛒")

# 1. Aapki app.cpp ko compile karna
comp = subprocess.run(["g++", "app.cpp", "-o", "yunus_bin"], capture_output=True, text=True)

if comp.returncode != 0:
    st.error("⚠️ آپ کی app.cpp میں کوڈنگ کا ایرر ہے:")
    st.code(comp.stderr)
else:
    # 2. Pehle sirf 2 cheezon ki qeematein lein
    st.subheader("مرحلہ 1: اشیاء کی قیمتیں درج کریں")
    apple = st.number_input("پہلی چیز کی قیمت (Apple):", min_value=0.0, step=10.0)
    mango = st.number_input("دوسری چیز کی قیمت (Mango):", min_value=0.0, step=10.0)

    # Pehle hissay ka bill app.cpp se chalana (cash = 0 rakh kar)
    if apple > 0 or mango > 0:
        pre_run = subprocess.run(["./yunus_bin"], input=f"{apple}\n{mango}\n0\n", capture_output=True, text=True)
        lines = pre_run.stdout.strip().splitlines()
        if lines:
            st.title(lines[0])  # Aapki app.cpp ki pehli cout line hi dukan ka naam banegi!
        st.info("\n".join(lines[1:-1]))  # Cash se pehle tak ka bill

        # 3. Ab Cash ka khana khulega
        st.subheader("مرحلہ 2: گاہک کی نقد رقم (Cash)")
        cash = st.number_input("گاہک نے کتنے پیسے دیے:", min_value=0.0, step=50.0)

        if st.button("🧾 حتمی بل پرنٹ کریں"):
            final_run = subprocess.run(["./yunus_bin"], input=f"{apple}\n{mango}\n{cash}\n", capture_output=True, text=True)
            st.success("✅ مکمل حتمی رسید (From app.cpp):")
            st.code(final_run.stdout)
