# 🔧 한글 폰트 깨짐 문제 해결 가이드

## ❓ 문제 증상

GUI 프로그램을 실행했을 때 한글이 네모 박스(□□□)로 표시되는 경우

---

## ✅ 해결 방법 (자동)

**버전 2.1부터 자동으로 운영체제별 한글 폰트를 선택합니다!**

업데이트된 `gui_main.py` 파일을 사용하면 자동으로 해결됩니다.

### 운영체제별 자동 선택 폰트

- **Windows**: 맑은 고딕 (Malgun Gothic)
- **macOS**: AppleGothic
- **Linux**: NanumGothic

---

## 🔧 수동 해결 방법 (자동이 안 될 경우)

### 방법 1: 시스템 기본 폰트 확인

Windows 제어판에서 "맑은 고딕" 폰트가 설치되어 있는지 확인하세요.

**확인 경로:**
1. 제어판 → 모양 및 개인 설정 → 글꼴
2. "맑은 고딕" 또는 "Malgun Gothic"이 있는지 확인

### 방법 2: 코드에서 직접 폰트 지정

`gui_main.py` 파일의 7번째 줄 근처에 있는 `get_korean_font()` 함수를 수정:

```python
def get_korean_font():
    """운영체제별 한글 폰트 자동 선택"""
    # 여기를 수정하세요
    return 'Gulim'  # 또는 'Dotum', 'Batang' 등 시스템에 있는 한글 폰트
```

**Windows에서 사용 가능한 한글 폰트:**
- `맑은 고딕` (권장)
- `Malgun Gothic` (영문명)
- `Gulim` (굴림)
- `Dotum` (돋움)
- `Batang` (바탕)
- `Gungsuh` (궁서)

### 방법 3: 환경 변수 설정 (고급)

Python 실행 전에 환경 변수 설정:

```bash
# Windows 명령 프롬프트
set PYTHONIOENCODING=utf-8
python gui_main.py

# PowerShell
$env:PYTHONIOENCODING="utf-8"
python gui_main.py
```

---

## 🆘 여전히 안 될 경우

### 진단 스크립트 실행

아래 코드를 `font_test.py`로 저장하고 실행해보세요:

```python
import tkinter as tk
from tkinter import font

root = tk.Tk()
root.withdraw()

print("시스템에 설치된 폰트 목록:")
available_fonts = font.families()
korean_fonts = [f for f in available_fonts if any(k in f for k in ['Gothic', 'Gulim', 'Dotum', 'Malgun', 'Nanum'])]

print("\n한글 폰트:")
for f in korean_fonts:
    print(f"  - {f}")

if not korean_fonts:
    print("\n⚠️ 한글 폰트가 설치되어 있지 않습니다!")
    print("권장: 나눔고딕 폰트를 다운로드하세요.")
    print("다운로드: https://hangeul.naver.com/2017/nanum")
else:
    print(f"\n✓ 추천 폰트: {korean_fonts[0]}")
```

**실행:**
```bash
python font_test.py
```

---

## 📥 한글 폰트 설치 (Linux)

Linux 사용자는 나눔고딕 설치:

```bash
# Ubuntu/Debian
sudo apt-get install fonts-nanum fonts-nanum-coding

# Fedora
sudo dnf install naver-nanum-fonts-common

# Arch Linux
sudo pacman -S ttf-nanum
```

설치 후 프로그램 재실행!

---

## 💡 빠른 임시 해결책

한글이 깨진 상태로 실행은 되나요? 그렇다면:

1. "내 수강이력 불러오기" 버튼 위치를 기억
2. "졸업 요건 진단하기" 버튼은 파란색 큰 버튼
3. 결과는 하단 텍스트 영역에 표시됩니다

진단 기능 자체는 정상 작동하므로, 발표 시연은 가능합니다!

---

## 📞 추가 도움

여전히 문제가 있다면:

1. 운영체제 버전 확인 (Windows 10/11, macOS 버전 등)
2. Python 버전 확인 (`python --version`)
3. 에러 메시지 스크린샷

위 정보를 제공하시면 더 정확한 해결책을 드릴 수 있습니다!

---

**업데이트:** 2024.11.29  
**버전:** 2.1 (한글 폰트 자동 선택 기능 추가)