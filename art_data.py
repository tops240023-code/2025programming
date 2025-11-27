"""
미술 작품 데이터 모듈
미술 작품의 이미지 URL, 제목, 화가, 설명을 저장
"""

ARTWORKS = [
    {
        "title": "프리마베라",
        "artist": "산드로 보티첼리",
        "image_url": "Sandro_Botticelli_-_La_Primavera_-_Google_Art_Project.jpg",
        "description": "1482년에 제작된 초기 르네상스 대표작으로, 봄의 도래와 사랑의 신화를 우아한 인물들로 표현했습니다."
    },
    {
        "title": "모나리자",
        "artist": "레오나르도 다 빈치",
        "image_url": "Mona_Lisa,_by_Leonardo_da_Vinci,_from_C2RMF_natural_color.jpg",
        "description": "1503년경에 그려진 세계에서 가장 유명한 초상화로, 스푸마토 기법과 미소의 신비로움이 특징입니다."
    },
    {
        "title": "대사들",
        "artist": "한스 홀바인",
        "image_url": "Hans_Holbein_the_Younger_-_The_Ambassadors_-_Google_Art_Project.jpg",
        "description": "1533년 작품으로, 두 외교관과 과학 기구를 세밀하게 묘사하며 바닥에는 왜곡된 해골이 숨어 있는 상징적 회화입니다."
    },
    {
        "title": "홀로페르네스의 목을 치는 유디트",
        "artist": "아르테미시아 젠틸레스키",
        "image_url": "Caravaggio_-_Giuditta_e_Oloferne_(ca._1599).jpg",
        "description": "1610년경에 그려진 바로크 걸작으로, 성서 속 유디트가 적장의 목을 베는 극적인 순간을 강렬한 대비로 포착했습니다."
    },
    {
        "title": "갈릴래아 바다의 폭풍에 있는 그리스도",
        "artist": "렘브란트 하르먼손 판 레인",
        "image_url": "Rembrandt_Christ_in_the_Storm_on_the_Lake_of_Galilee.jpg",
        "description": "1633년 작품으로, 폭풍 속 배에서 제자들과 함께 있는 예수의 기적을 드라마틱한 빛과 움직임으로 담았습니다."
    },
    {
        "title": "야경",
        "artist": "렘브란트 하르먼손 판 레인",
        "image_url": "La_ronda_de_noche,_por_Rembrandt_van_Rijn.jpg",
        "description": "1642년에 완성된 거대한 집단 초상화로, 시민방위대의 역동적인 순간과 렘브란트의 빛 표현이 돋보입니다."
    },
    {
        "title": "진주 귀걸이를 한 소녀",
        "artist": "요하네스 페르메이르",
        "image_url": "1665_Girl_with_a_Pearl_Earring.jpg",
        "description": "1665년경 제작된 네덜란드 황금시대의 대표 초상화로, 빛나는 진주와 소녀의 시선이 관람자를 사로잡습니다."
    },
    {
        "title": "마라의 죽음",
        "artist": "자크루이 다비드",
        "image_url": "Jacques-Louis_David_-_Marat_assassinated_-_Google_Art_Project_2.jpg",
        "description": "1793년 프랑스 혁명의 순교자 장폴 마라를 묘사한 신고전주의 작품으로, 차분한 구성이 비극성을 강조합니다."
    },
    {
        "title": "오필리아",
        "artist": "존 에버렛 밀레이",
        "image_url": "960px-John_Everett_Millais_-_Ophelia_-_Google_Art_Project.jpg",
        "description": "1852년 라파엘전파의 대표작으로, 셰익스피어의 비극 속 오필리아가 꽃들 사이 강물에 떠 있는 장면을 섬세하게 표현했습니다."
    },
    {
        "title": "휘슬러의 어머니",
        "artist": "제임스 맥닐 휘슬러",
        "image_url": "Whistlers_Mother_high_res.jpg",
        "description": "1871년 작품으로 정식 제목은 '회색과 흑색의 배치 No.1'이며, 간결한 구성으로 어머니의 품위를 담아냈습니다."
    },
    {
        "title": "그로스 클리닉",
        "artist": "토마스 이킨스",
        "image_url": "Thomas_Eakins,_American_-_Portrait_of_Dr._Samuel_D._Gross_(The_Gross_Clinic)_-_Google_Art_Project.jpg",
        "description": "1875년 필라델피아 외과 수술 장면을 사실적으로 그린 작품으로, 교육과 과학의 진보를 기념합니다."
    },
    {
        "title": "물랭 드 라 갈레트의 무도회",
        "artist": "피에르 오귀스트 르누아르",
        "image_url": "Auguste_Renoir_-_Dance_at_Le_Moulin_de_la_Galette_-_Google_Art_Project.jpg",
        "description": "1876년 인상주의 걸작으로, 파리 몽마르트르의 야외 무도회에서 즐거운 군중과 빛의 떨림을 포착했습니다."
    },
    {
        "title": "마담 X의 초상화",
        "artist": "존 싱어 사전트",
        "image_url": "330px-Madame_X_(Madame_Pierre_Gautreau),_John_Singer_Sargent,_1884_(unfree_frame_crop).jpg",
        "description": "1884년 파리 사교계 인물 마담 고트로를 그린 초상으로, 대담한 포즈와 드레스가 공개 당시 큰 화제를 모았습니다."
    },
    {
        "title": "그랑드자트섬의 일요일 오후",
        "artist": "조르주 쇠라",
        "image_url": "A_Sunday_on_La_Grande_Jatte,_Georges_Seurat,_1884.jpg",
        "description": "1884~1886년에 제작된 점묘법 대표작으로, 파리 시민들의 여유로운 휴일 풍경을 색채 점들로 구성했습니다."
    },
    {
        "title": "밤의 카페 테라스",
        "artist": "빈센트 반 고흐",
        "image_url": "Vincent_van_Gogh_(1853-1890)_Caféterras_bij_nacht_(place_du_Forum)_Kröller-Müller_Museum_Otterlo_23-8-2016_13-35-40.jpg",
        "description": "1888년 아를에서 그려진 작품으로, 노란빛 카페와 파란 밤하늘의 대비가 따뜻하면서도 환상적인 분위기를 만듭니다."
    },
    {
        "title": "별이 빛나는 밤",
        "artist": "빈센트 반 고흐",
        "image_url": "Van_Gogh_-_Starry_Night_-_Google_Art_Project.jpg",
        "description": "1889년 생레미 요양원에서 그려진 밤하늘 풍경으로, 소용돌이치는 별과 사이프러스 나무가 강렬한 감정을 전합니다."
    },
    {
        "title": "수염 없는 자화상",
        "artist": "빈센트 반 고흐",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/07/Vincent_van_Gogh_-_Self-portrait_without_Beard_-_Google_Art_Project.jpg/1280px-Vincent_van_Gogh_-_Self-portrait_without_Beard_-_Google_Art_Project.jpg",
        "description": "1889년에 그려진 드문 수염 없는 자화상으로, 반 고흐가 정신적 고통 속에서도 자신을 응시하는 시선을 담았습니다."
    },
    {
        "title": "절규",
        "artist": "에드바르 뭉크",
        "image_url": "Edvard_Munch,_1893,_The_Scream,_oil,_tempera_and_pastel_on_cardboard,_91_x_73_cm,_National_Gallery_of_Norway.jpg",
        "description": "1893년 표현주의 대표작으로, 극도의 불안과 절망을 절박한 형태와 강렬한 색으로 표현했습니다."
    },
    {
        "title": "물랭 루즈에서",
        "artist": "앙리 드 툴루즈로트레크",
        "image_url": "Henri_de_Toulouse-Lautrec_-_At_the_Moulin_Rouge_-_Google_Art_Project.jpg",
        "description": "1895년경 파리의 유명한 카바레를 배경으로 한 작품으로, 몽마르트르 예술가들의 밤 문화와 생동감을 담았습니다."
    },
    {
        "title": "타오르는 6월",
        "artist": "프레더릭 레이튼 경",
        "image_url": "Flaming_June,_by_Frederic_Lord_Leighton_(1830-1896).jpg",
        "description": "1895년경의 작품으로, 오렌지빛 드레스를 입고 잠든 여인의 모습이 강렬한 색감과 고요한 분위기로 대비됩니다."
    }
]

# 오답용 보기 생성에 사용할 다른 작품 제목과 화가 이름
OTHER_TITLES = [
    "기억의 지속", "수련", "해바라기", "인상·해돋이", "아비뇽의 아가씨들",
    "게르니카", "물의 여인들", "검은 사각형", "붉은 방", "작은 재난",
    "봄날", "에메랄드 정원", "황금의 비", "푸른 추억", "달빛의 노래"
]

OTHER_ARTISTS = [
    "미켈란젤로", "라파엘로", "클로드 모네", "폴 세잔", "파블로 피카소",
    "마르크 샤갈", "바실리 칸딘스키", "잭슨 폴록", "앤디 워홀", "조지아 오키프",
    "구스타프 클림트", "장 미셸 바스키아"
]

