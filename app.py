import streamlit as st
import google.generativeai as genai
from huggingface_hub import InferenceClient
import io

# 💡 여기에 본인의 실제 API 키를 입력하세요
HF_TOKEN = "구글AI스튜디오에서_복사한_AIzaSy로_시작하는_진짜_키를_여기에_넣으세요"
GOOGLE_API_KEY = "구글AI스튜디오에서_복사한_AIzaSy로_시작하는_진짜_키를_여기에_넣으세요"

# 구글 API 초기화
genai.configure(api_key=GOOGLE_API_KEY)

# --- 🎨 웹사이트 화면 레이아웃 설정 ---
st.set_page_config(page_title="나만의 AI 화가", layout="centered")
st.title("🧙‍♂️ 맞춤형 AI 이미지 생성기")
st.write("원하는 그림을 한글로 입력하고, 아래 옵션을 선택해 보세요.")

# 1. 요구사항 구현: 화풍 선택 상자 (Drop-down)
style_option = st.selectbox(
    "🎨 원하는 그림의 화풍을 선택하세요:",
    ("선택 안 함", "3D 디즈니/픽사 스타일", "일본 애니메이션 스타일", "실사 사진(Photorealistic)", "사이버펑크")
)

# 2. 텍스트 입력창
prompt_korean = st.text_input("📝 어떤 그림을 그릴까요?", "우주를 탐험하는 아기 고양이")

# 3. 그림 그리기 버튼 작동
if st.button("🚀 그림 그리기 시작"):
    if not GOOGLE_API_KEY or GOOGLE_API_KEY == "YOUR_GOOGLE_API_KEY_HERE":
        st.error("구글 API 키(GOOGLE_API_KEY)를 올바르게 입력해 주세요!")
    else:
        with st.spinner("AI가 요청 사항에 맞춰 번역 및 그림 제작 중입니다..."):
            try:
                # 스타일 옵션 접목
                final_korean_prompt = f"{prompt_korean}, 스타일: {style_option}" if style_option != "선택 안 함" else prompt_korean
                
                # Gemini 엔진을 활용해 한글 -> 영어 자동 번역
                translation_model = genai.GenerativeModel("gemini-2.5-flash")
                response = translation_model.generate_content(
                    f"Translate this into a detailed English image prompt. Output ONLY the English: {final_korean_prompt}"
                )
                english_prompt = response.text.strip()
                
                # 허깅페이스 FLUX 엔진으로 이미지 생성
                client = InferenceClient(model="black-forest-labs/FLUX.1-schnell", token=HF_TOKEN)
                image = client.text_to_image(english_prompt)
                
                # 4. 결과 출력 및 다운로드 기능 구현
                st.image(image, caption="완성된 이미지", use_container_width=True)
                
                # 이미지를 저장 가능한 바이트 데이터로 변환
                img_byte_arr = io.BytesIO()
                image.save(img_byte_arr, format='PNG')
                img_byte_arr = img_byte_arr.getvalue()
                
                # 다운로드 버튼 표시
                st.download_button(
                    label="💾 이미지 컴퓨터에 저장하기",
                    data=img_byte_arr,
                    file_name="ai_generated_image.png",
                    mime="image/png"
                )
                
            except Exception as e:
                st.error(f"오류가 발생했습니다: {e}")
