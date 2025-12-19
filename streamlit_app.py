import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="CELESTIUM", layout="wide", initial_sidebar_state="collapsed")

# 2. CSS 스타일 (배너, 구분선, 카드 디자인)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');
    .stApp {background-color: #050505; font-family: 'Orbitron', sans-serif;}
    .banner-container {width: 100%; padding: 80px 0 20px 0; text-align: center;}
    .banner-text {color: #FFFFFF !important; font-size: 80px; font-weight: 900; letter-spacing: 20px; text-shadow: 0 0 15px #fff, 0 0 30px #00d2ff; margin: 0;}
    .custom-divider {height: 2px; width: 80%; margin: 40px auto; background: linear-gradient(90deg, transparent, #00d2ff, #fff, #00d2ff, transparent); box-shadow: 0 0 10px #00d2ff;}
    .video-grid {display: flex; gap: 50px; justify-content: center; flex-wrap: wrap; padding: 20px 50px;}
    .celestium-card {width: 480px; text-decoration: none !important; transition: transform 0.3s ease; display: inline-block;}
    .thumbnail {width: 100%; height: 270px; background: #111; border: 2px solid #333; border-radius: 4px; display: flex; justify-content: center; align-items: center;}
    .celestium-card:hover {transform: scale(1.05);}
    .celestium-card:hover .thumbnail {border-color: #ffffff; box-shadow: 0 0 15px rgba(0, 210, 255, 0.4);}
    .card-title {margin-top: 15px; color: #ffffff; font-size: 22px; font-weight: 700; letter-spacing: 2px; text-align: left;}
    .card-subtitle {color: #666; font-family: sans-serif; font-size: 14px; margin-top: 5px; text-align: left;}
    #MainMenu, footer, header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# 3. 배너 및 구분선 출력
st.markdown('<div class="banner-container"><h1 class="banner-text">CELESTIUM</h1></div>', unsafe_allow_html=True)
st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

# 4. 카드 섹션 (에러 방지를 위해 모든 공백을 제거한 안전한 HTML 스트링)
html_cards = (
    '<div class="video-grid">'
    '<a href="https://celestium-project.streamlit.app/" target="_blank" class="celestium-card">'
    '<div class="thumbnail"><div style="color: #444; font-size: 80px; font-weight: 900;">I</div></div>'
    '<div class="card-title">CELESTIUM I</div>'
    '<div class="card-subtitle">Access the primary star system archive.</div>'
    '</a>'
    '<a href="https://celestium-project2.streamlit.app/" target="_blank" class="celestium-card">'
    '<div class="thumbnail"><div style="color: #444; font-size: 80px; font-weight: 900;">II</div></div>'
    '<div class="card-title">CELESTIUM II</div>'
    '<div class="card-subtitle">Access the secondary celestial sequence.</div>'
    '</a>'
    '</div>'
)

st.markdown(html_cards, unsafe_allow_html=True)