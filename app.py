import streamlit as st
import pandas as pd

# 레이아웃 설정
st.set_page_config(layout="wide", page_title="CleanAPP Dashboard")

# 디자인 설정 (CSS)
st.markdown("""
    <style>
    .stApp { background-color: #F4F6F9; }
    .header { background-color: #0A182C; padding: 20px; color: white; border-radius: 10px; margin-bottom: 20px; }
    .kpi-box { background: white; padding: 20px; border-radius: 8px; border: 1px solid #d1d1d1; text-align: center; }
    </style>
""", unsafe_allow_html=True)

# 헤더
st.markdown('<div class="header"><h1>CleanAPP 모니터링 시스템</h1></div>', unsafe_allow_html=True)

# 데이터
menu = st.sidebar.radio("점검 항목", ["전체 현황", "청결 점검", "위생 위반"])
st.subheader(f"선택 항목: {menu}")

cols = st.columns(5)
data = {"점검": 72, "완료": 0, "위반": 42, "우수": 1, "사고": 20}
for i, (k, v) in enumerate(cols):
    cols[i].markdown(f'<div class="kpi-box"><h3>{k}</h3><h2>{v}</h2></div>', unsafe_allow_html=True)