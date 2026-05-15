import streamlit as st

# 페이지 설정
st.set_page_config(
    page_title="자기소개",
    page_icon="👤",
    layout="centered"
)

# 헤더 섹션
st.title("👤안녕하세요"
".")

# 프로필 정보 섹션
col1, col2 = st.columns([1, 2])
with col1:
    st.markdown("### 프로필")
    st.write("사진이 읎엉...")

with col2:
    st.markdown("### 소개")
    st.write("저는 가혜원이라고 합니당.")

# 관심사 섹션
st.divider()
st.markdown("### 🎯 관심사")
st.write("이 글을 보는 당신.")

# 기술 스택 섹션
st.markdown("### 💻 기술 스택")
st.write("사용할 수 있는 기술을 입력해주세요.")

# 연락처 섹션
st.divider()
st.markdown("### 📧 연락처")
st.write("khwkhw2006@naver.com")