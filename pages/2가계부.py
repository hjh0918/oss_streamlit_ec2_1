import streamlit as st
from datetime import date

st.title("📒 가계부")
st.divider()

CATEGORIES = ["식비", "교통비", "주거비", "의료비", "교육비", "여가/취미", "쇼핑/의류", "통신비", "기타"]

st.subheader("지출 추가")
col1, col2 = st.columns(2)
with col1:
    exp_date = st.date_input("날짜", value=date.today())
    category = st.selectbox("카테고리", CATEGORIES)
with col2:
    amount = st.number_input("금액 (원)", min_value=0, step=1000)
    memo = st.text_input("메모 (선택)")

if st.button("저장", use_container_width=True):
    if amount > 0:
        if "ledger" not in st.session_state:
            st.session_state.ledger = []
        st.session_state.ledger.append({
            "날짜": str(exp_date),
            "카테고리": category,
            "금액": amount,
            "메모": memo if memo else "-"
        })
        st.success("저장되었습니다!")
    else:
        st.warning("금액을 입력해주세요.")

st.divider()

st.subheader("📋 지출 내역")
if "ledger" in st.session_state and st.session_state.ledger:
    total = sum(r["금액"] for r in st.session_state.ledger)
    st.metric("총 지출", f"{total:,}원")

    for i, row in enumerate(reversed(st.session_state.ledger)):
        col1, col2, col3, col4 = st.columns([2, 2, 2, 2])
        with col1:
            st.write(row["날짜"])
        with col2:
            st.write(row["카테고리"])
        with col3:
            st.write(f"{row['금액']:,}원")
        with col4:
            st.write(row["메모"])
else:
    st.info("아직 지출 내역이 없습니다. 위에서 추가해보세요!")