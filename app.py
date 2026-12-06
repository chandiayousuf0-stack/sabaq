import streamlit as st
import subprocess

st.set_page_config(page_title="Yunus Shop C++ POS", page_icon="🛒")
st.title("🛒 یونس شاپ C++ لائیو سافٹ ویئر")
st.caption("اس ویب اسکرین کے پیچھے آپ کی اپنی app.cpp فائل کام کر رہی ہے")

# 1. Server par app.cpp ko compile karna
compile_process = subprocess.run(["g++", "app.cpp", "-o", "yunus_bin"], capture_output=True, text=True)

if compile_process.returncode != 0:
    st.error("⚠️ آپ کی app.cpp فائل میں کوڈنگ کا ایرر ہے:")
    st.code(compile_process.stderr)
else:
    # 2. Web screen par user se qeematein lena
    apple = st.number_input("سیب کی قیمت (Apple Price):", min_value=0.0, step=10.0)
    mango = st.number_input("آم کی قیمت (Mango Price):", min_value=0.0, step=10.0)
    cash = st.number_input("گاہک نے کتنے پیسے دیے (Cash Given):", min_value=0.0, step=50.0)  

    if st.button("🧾 بل بنائیں (Run app.cpp)"):
        # 3. Teeno qeematein seedha app.cpp ke cin mein bhejna
        inputs = f"{apple}\n{mango}\n{cash}\n"
        run_process = subprocess.run(["./yunus_bin"], input=inputs, capture_output=True, text=True)
        
        st.success("✅ آپ کی app.cpp کا تیار کردہ بل:") 
        st.code(run_process.stdout)
