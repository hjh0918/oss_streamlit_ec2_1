import streamlit as st

st.title("마이페이지")
st.divider()

st.subheader("👤 내 정보")
name = st.text_input("이름을 입력하세요", placeholder="홍길동")
age = st.number_input("나이", min_value=1, max_value=100, value=20)

if st.button("저장", use_container_width=True):
    if name:
        st.success(f"{name}님 ({age}세) 정보가 저장되었습니다!")
    else:
        st.warning("이름을 입력해주세요.")

st.divider()

st.subheader("소비 성향 진단")
style = st.selectbox("나의 소비 스타일은?", ["절약형", "균형형", "충동형", "투자형"])

if st.button("진단하기", use_container_width=True):
    if style == "절약형":
        st.info("절약형: 꼼꼼하게 지출을 관리하는 타입이에요!")
    elif style == "균형형":
        st.info("균형형: 소비와 저축의 균형을 잘 맞추는 타입이에요!")
    elif style == "충동형":
        st.info("충동형: 즉흥적인 소비가 많은 타입이에요. 가계부 작성을 추천해요!")
    elif style == "투자형":
        st.info("투자형: 미래를 위한 투자를 즐기는 타입이에요!")