"""
미술 작품 퀴즈 앱
Streamlit을 사용한 미술 작품 퀴즈 웹 애플리케이션
"""

import streamlit as st
import random
import requests
from pathlib import Path

# 미술 작품 데이터는 별도 모듈에서 불러옵니다 (더 깔끔하고 안전함)
from art_data import ARTWORKS, OTHER_TITLES, OTHER_ARTISTS


# 이미지 폴더와 경로 정리: ARTWORKS의 image_url 필드에서 파일 이름을 추출하고
# 로컬 폴더 '미술작품 사진' 안의 실제 파일로 매핑합니다. 존재하면 'image_path'에 기록합니다.
HERE = Path(__file__).parent
IMAGES_DIR = HERE / "미술작품 사진"

def normalize_image_paths():
    """ARTWORKS 항목들을 스캔하여 로컬 이미지 파일이 있으면 'image_path'를 설정합니다.

    동작 방식 (순차):
    1) image_url 문자열에서 파일명(마지막 path component)을 추출합니다.
    2) IMAGES_DIR/파일명 이 존재하면 그 경로를 사용합니다.
    3) 없으면 IMAGES_DIR 안에서 파일명 일부(케이스 무시)를 포함하는 파일을 찾아 사용합니다.
    4) 최종적으로 찾지 못하면 기존 image_url을 그대로 사용합니다.
    """
    try:
        files = list(IMAGES_DIR.iterdir()) if IMAGES_DIR.exists() else []
    except Exception:
        files = []

    for a in ARTWORKS:
        raw = a.get("image_url", "") or ""
        
        # "미술작품 사진/"으로 시작하는 상대 경로를 절대 경로로 변환
        if raw.startswith("미술작품 사진/"):
            file_name = raw.replace("미술작품 사진/", "")
            candidate = IMAGES_DIR / file_name
            if candidate.exists():
                a["image_path"] = str(candidate)
                continue
        
        # Path.name은 문자열에 역슬래시나 슬래시가 섞여 있어도 마지막 부분을 반환
        fname = Path(raw).name
        candidate = IMAGES_DIR / fname
        if candidate.exists():
            a["image_path"] = str(candidate)
            continue

        # 케이스-인서시티브 부분 매칭 (파일명이 달라 일부만 포함되는 경우 대비)
        lowered = fname.lower()
        found = None
        for p in files:
            if lowered and lowered in p.name.lower():
                found = p
                break

        # 일부 토큰으로 매칭 시도 (앞 6글자 등)
        if not found and fname:
            token = fname[:6]
            for p in files:
                if token.lower() in p.name.lower():
                    found = p
                    break

        if found:
            a["image_path"] = str(found)
        else:
            # 못 찾으면 원래 값을 그대로 두되 키 이름은 image_path로 통일
            a["image_path"] = raw


# 호출하여 ARTWORKS에 image_path를 채웁니다
normalize_image_paths()

# 페이지 설정
st.set_page_config(
    page_title="미술 작품 퀴즈",
    page_icon="🎨",
    layout="wide"
)

# 세션 상태 초기화
if 'quiz_started' not in st.session_state:
    st.session_state.quiz_started = False
if 'current_artwork' not in st.session_state:
    st.session_state.current_artwork = None
if 'question_type' not in st.session_state:
    st.session_state.question_type = None  # "title" or "artist"
if 'answer_type' not in st.session_state:
    st.session_state.answer_type = None  # "multiple_choice" or "text_input"
if 'user_answer' not in st.session_state:
    st.session_state.user_answer = None
if 'answer_submitted' not in st.session_state:
    st.session_state.answer_submitted = False
if 'is_correct' not in st.session_state:
    st.session_state.is_correct = False


def check_internet_connection():
    """인터넷 연결 확인"""
    try:
        response = requests.get("https://www.google.com", timeout=3)
        return response.status_code == 200
    except Exception:
        return False


def generate_wrong_answers(correct_answer, answer_list, count=3):
    """오답 보기 생성"""
    wrong_answers = []
    available_answers = [a for a in answer_list if a != correct_answer]
    
    # 중복 없이 랜덤 선택
    selected = random.sample(available_answers, min(count, len(available_answers)))
    wrong_answers.extend(selected)
    
    # 부족한 경우 랜덤 생성
    while len(wrong_answers) < count:
        fake_answer = f"작품 {random.randint(1, 100)}"
        if fake_answer not in wrong_answers and fake_answer != correct_answer:
            wrong_answers.append(fake_answer)
    
    return wrong_answers[:count]


def start_quiz():
    """퀴즈 시작"""
    # 랜덤 작품 선택
    st.session_state.current_artwork = random.choice(ARTWORKS)
    
    # 랜덤 질문 타입 선택 (제목 또는 화가)
    st.session_state.question_type = random.choice(["title", "artist"])
    
    # 랜덤 답변 타입 선택 (4지선다 또는 직접 입력)
    st.session_state.answer_type = random.choice(["multiple_choice", "text_input"])
    
    # 상태 초기화
    st.session_state.user_answer = None
    st.session_state.answer_submitted = False
    st.session_state.is_correct = False
    st.session_state.quiz_started = True


def check_answer(user_answer, correct_answer):
    """정답 확인 (대소문자 및 공백 무시)"""
    if user_answer is None:
        return False
    
    # 공백 제거 및 소문자 변환
    user_clean = user_answer.strip().lower()
    correct_clean = correct_answer.strip().lower()
    
    return user_clean == correct_clean


def main():
    """메인 함수"""
    st.title("🎨 미술 작품 퀴즈")
    st.markdown("---")

    # 인터넷 연결 상태 안내
    if not check_internet_connection():
        st.error("인터넷 연결에 오류가 있습니다! 인터넷 연결을 확인해주세요 :)")
    
    # 퀴즈 시작 버튼
    if not st.session_state.quiz_started:
        st.markdown("### 퀴즈를 시작해보세요!")
        st.markdown("미술 작품을 보고 제목이나 화가를 맞춰보세요.")
        
        if st.button("퀴즈 시작", type="primary", use_container_width=True):
            start_quiz()
            st.rerun()
    
    # 퀴즈 진행 중
    if st.session_state.quiz_started and st.session_state.current_artwork:
        artwork = st.session_state.current_artwork
        
        # 이미지 표시 (로컬 파일 우선, 없으면 URL 사용)
        try:
            # 로컬 파일 경로가 있고 실제 파일이 존재하면 로컬 파일 사용
            image_path = artwork.get("image_path", "")
            
            # image_path가 URL이 아닌 실제 파일 경로인지 확인
            if image_path:
                path_obj = Path(image_path)
                # 절대 경로이고 파일이 존재하면 로컬 파일 사용
                if path_obj.exists() and path_obj.is_file():
                    st.image(
                        str(image_path),
                        use_container_width=True,
                        caption="이 작품에 대해 맞춰보세요!"
                    )
                else:
                    # 로컬 파일이 없거나 URL이면 URL 사용
                    image_url = artwork.get("image_url", image_path)
                    st.image(
                        image_url,
                        use_container_width=True,
                        caption="이 작품에 대해 맞춰보세요!"
                    )
            else:
                # image_path가 없으면 URL 사용
                st.image(
                    artwork["image_url"],
                    use_container_width=True,
                    caption="이 작품에 대해 맞춰보세요!"
                )
        except Exception as e:
            st.error(f"이미지를 불러오는 중 오류가 발생했습니다: {str(e)}")
            # URL이 있으면 링크 제공
            if artwork.get("image_url"):
                st.info(f"이미지가 보이지 않는다면 [여기서 직접 열어보세요]({artwork['image_url']}).")
        
        st.markdown("---")
        
        # 질문 표시
        if st.session_state.question_type == "title":
            st.markdown("### ❓ 이 그림의 제목은 무엇일까요?")
            correct_answer = artwork["title"]
        else:  # artist
            st.markdown("### ❓ 이 그림을 그린 화가는 누구일까요?")
            correct_answer = artwork["artist"]
        
        # 답변 입력 영역
        if not st.session_state.answer_submitted:
            if st.session_state.answer_type == "multiple_choice":
                # 4지선다
                if st.session_state.question_type == "title":
                    wrong_answers = generate_wrong_answers(
                        correct_answer, 
                        [a["title"] for a in ARTWORKS] + OTHER_TITLES,
                        3
                    )
                else:  # artist
                    wrong_answers = generate_wrong_answers(
                        correct_answer,
                        [a["artist"] for a in ARTWORKS] + OTHER_ARTISTS,
                        3
                    )
                
                # 정답 포함하여 섞기
                all_answers = [correct_answer] + wrong_answers
                random.shuffle(all_answers)
                
                selected_answer = st.radio(
                    "보기를 선택하세요:",
                    all_answers,
                    key="multiple_choice"
                )
                
                col1, col2 = st.columns([1, 1])
                with col1:
                    if st.button("정답 제출", type="primary", use_container_width=True):
                        st.session_state.user_answer = selected_answer
                        st.session_state.is_correct = check_answer(selected_answer, correct_answer)
                        st.session_state.answer_submitted = True
                        st.rerun()
                
                with col2:
                    if st.button("다시 시작", use_container_width=True):
                        st.session_state.quiz_started = False
                        st.rerun()
            
            else:  # text_input
                # 직접 입력 (form을 사용하여 엔터 키로 제출 가능)
                with st.form("answer_form", clear_on_submit=False):
                    user_input = st.text_input(
                        "정답을 입력하세요:",
                        key="text_input",
                        placeholder="작품 제목 또는 화가 이름을 입력하세요 (엔터로 제출 가능)"
                    )
                    
                    col1, col2 = st.columns([1, 1])
                    with col1:
                        submitted = st.form_submit_button("정답 제출", type="primary", use_container_width=True)
                    
                    with col2:
                        reset_quiz = st.form_submit_button("다시 시작", use_container_width=True)
                    
                    if submitted:
                        if user_input and user_input.strip():
                            st.session_state.user_answer = user_input
                            st.session_state.is_correct = check_answer(user_input, correct_answer)
                            st.session_state.answer_submitted = True
                            st.rerun()
                        else:
                            st.warning("답을 입력해주세요!")
                    
                    if reset_quiz:
                        st.session_state.quiz_started = False
                        st.rerun()
        
        # 정답 확인 결과 표시
        if st.session_state.answer_submitted:
            st.markdown("---")
            
            if st.session_state.is_correct:
                st.success("### ✅ 정답입니다!")
                st.markdown(f"**작품 제목:** {artwork['title']}")
                st.markdown(f"**화가:** {artwork['artist']}")
            else:
                st.error("### ❌ 오답입니다")
                st.markdown(f"**작품 제목:** {artwork['title']}")
                st.markdown(f"**화가:** {artwork['artist']}")
                st.markdown("---")
                st.info(f"**작품 설명:** {artwork['description']}")
            
            st.markdown("---")
            
            col1, col2 = st.columns([1, 1])
            with col1:
                if st.button("다음 퀴즈", type="primary", use_container_width=True):
                    start_quiz()
                    st.rerun()
            
            with col2:
                if st.button("퀴즈 종료", use_container_width=True):
                    st.session_state.quiz_started = False
                    st.rerun()


if __name__ == "__main__":
    main()

