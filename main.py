import streamlit as st

st.set_page_config(page_title="MoneyLog", layout="wide")

st.title("MoneyLog")
st.caption("재무 관리 앱")

st.divider()

st.markdown("""
    <div style="background-color:#f0f2f6; padding:15px; border-radius:10px; border:1px solid #dfe1e5; margin-bottom:20px;">
        <h3 style="margin:0; color:#31333f;">과제 제출자</h3>
        <p style="margin:0; font-size:16px;"><b>학번:</b> 2021204080</p>
        <p style="margin:0; font-size:16px;"><b>이름:</b> 허재호</p>
    </div>
""", unsafe_allow_html=True)

st.subheader("메뉴")
st.page_link("pages/1마이페이지.py", label="마이페이지")
st.page_link("pages/2가계부.py", label="가계부")