import streamlit as st
import joblib

model = joblib.load("house_model.joblib")
st.title("🏠 월세 예측 서비스")

# -------- 기능 A --------
st.subheader("기능A: 월세 예측")
area = st.number_input("면적(평)", min_value=5, max_value=60, value=15)
room = st.slider("방 개수", 1,5,2)
dist = st.number_input("역까지 거리(분)",1,30,10)

if st.button("예측 실행"):
    pred = model.predict([[area, room, dist]])
    pred_rent = pred[0]
    st.success(f"예측 월세: {pred_rent:.1f} 만원")
    st.session_state["pred_rent"] = pred_rent

# -------- 기능 B --------
st.divider()
st.subheader("기능B: 두 집 비교")
col1, col2 = st.columns(2)
with col1:
    st.markdown("**집A**")
    a_area = st.number_input("A 면적",5,60,15, key="aa")
    a_room = st.slider("A 방수",1,5,2, key="ar")
    a_dist = st.number_input("A 역거리",1,30,10, key="ad")
with col2:
    st.markdown("**집B**")
    b_area = st.number_input("B 면적",5,60,18, key="ba")
    b_room = st.slider("B 방수",1,5,2, key="br")
    b_dist = st.number_input("B 역거리",1,30,8, key="bd")

if st.button("두 집 비교하기"):
    pa = model.predict([[a_area,a_room,a_dist]])[0]
    pb = model.predict([[b_area,b_room,b_dist]])[0]
    st.write(f"🏠 집A 예측월세: {pa:.1f} 만원")
    st.write(f"🏠 집B 예측월세: {pb:.1f} 만원")

# -------- 기능 C --------
st.divider()
st.subheader("기능C: 예산 적정 판단")
budget = st.number_input("나의 월세 예산(만원)", min_value=10, max_value=300, value=80)
if "pred_rent" in st.session_state:
    pr = st.session_state["pred_rent"]
    st.info(f"기능A의 예측 월세：{pr:.1f} 만원 / 입력예산：{budget} 만원")
    if pr <= budget:
        st.success("✅ 예산 범위 내 적정 금액입니다.")
    else:
        st.warning("⚠️ 예산을 초과합니다.")
