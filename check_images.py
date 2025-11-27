"""
이미지 URL 및 로컬 파일 확인 스크립트
"""
import requests
from pathlib import Path
from art_data import ARTWORKS

HERE = Path(__file__).parent
IMAGES_DIR = HERE / "미술작품 사진"

def check_image_url(url, timeout=5):
    """이미지 URL 접근 가능 여부 확인"""
    try:
        response = requests.head(url, timeout=timeout, allow_redirects=True)
        if response.status_code == 200:
            return True, "OK"
        elif response.status_code == 403:
            return False, "접근 금지 (403)"
        elif response.status_code == 404:
            return False, "파일 없음 (404)"
        else:
            return False, f"상태 코드: {response.status_code}"
    except requests.exceptions.Timeout:
        return False, "타임아웃"
    except requests.exceptions.ConnectionError:
        return False, "연결 오류"
    except Exception as e:
        return False, f"오류: {str(e)}"

def find_local_file(image_url):
    """로컬 파일 찾기"""
    if not IMAGES_DIR.exists():
        return None
    
    fname = Path(image_url).name
    candidate = IMAGES_DIR / fname
    if candidate.exists():
        return str(candidate)
    
    # 부분 매칭 시도
    files = list(IMAGES_DIR.iterdir())
    lowered = fname.lower()
    for p in files:
        if lowered and lowered in p.name.lower():
            return str(p)
    
    # 토큰 매칭
    if fname:
        token = fname[:10]
        for p in files:
            if token.lower() in p.name.lower():
                return str(p)
    
    return None

print("=" * 80)
print("이미지 URL 및 로컬 파일 확인 결과")
print("=" * 80)
print()

problems = []
warnings = []

for i, artwork in enumerate(ARTWORKS, 1):
    title = artwork["title"]
    artist = artwork["artist"]
    image_url = artwork["image_url"]
    
    print(f"[{i}] {title} - {artist}")
    print(f"    URL: {image_url[:80]}...")
    
    # URL 확인
    url_ok, url_status = check_image_url(image_url)
    if url_ok:
        print(f"    URL 상태: ✅ {url_status}")
    else:
        print(f"    URL 상태: ❌ {url_status}")
        problems.append({
            "title": title,
            "artist": artist,
            "issue": f"URL 접근 불가: {url_status}",
            "url": image_url
        })
    
    # 로컬 파일 확인
    local_file = find_local_file(image_url)
    if local_file:
        print(f"    로컬 파일: ✅ {Path(local_file).name}")
    else:
        print(f"    로컬 파일: ⚠️  없음 (URL에만 의존)")
        if not url_ok:
            warnings.append({
                "title": title,
                "artist": artist,
                "issue": "로컬 파일 없음 + URL 접근 불가",
                "url": image_url
            })
    
    print()

print("=" * 80)
print("요약")
print("=" * 80)

if problems:
    print(f"\n❌ 문제가 있는 작품 ({len(problems)}개):")
    for p in problems:
        print(f"  - {p['title']} ({p['artist']}): {p['issue']}")
        print(f"    URL: {p['url']}")
else:
    print("\n✅ 모든 URL이 정상적으로 접근 가능합니다.")

if warnings:
    print(f"\n⚠️  주의가 필요한 작품 ({len(warnings)}개):")
    for w in warnings:
        print(f"  - {w['title']} ({w['artist']}): {w['issue']}")

if not problems and not warnings:
    print("\n✅ 모든 이미지가 정상적으로 작동합니다!")

