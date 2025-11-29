"""
한글 폰트 진단 스크립트
설치된 한글 폰트를 확인하고 권장 폰트를 제시합니다.
"""

import tkinter as tk
from tkinter import font
import platform

def main():
    print("="*60)
    print("  한글 폰트 진단 도구")
    print("="*60)
    print()
    
    # 운영체제 정보
    print(f"운영체제: {platform.system()} {platform.release()}")
    print(f"Python 버전: {platform.python_version()}")
    print()
    
    # tkinter 창 생성 (숨김)
    root = tk.Tk()
    root.withdraw()
    
    # 설치된 폰트 목록 가져오기
    print("시스템 폰트 분석 중...")
    available_fonts = sorted(font.families())
    
    # 한글 폰트 필터링
    korean_keywords = [
        'Gothic', 'Gulim', 'Dotum', 'Malgun', 'Nanum', 
        'Batang', 'Gungsuh', 'Apple', 'NanumBarun'
    ]
    korean_fonts = [
        f for f in available_fonts 
        if any(k in f for k in korean_keywords)
    ]
    
    print()
    print("="*60)
    print(f"발견된 한글 폰트: {len(korean_fonts)}개")
    print("="*60)
    
    if korean_fonts:
        print()
        for i, f in enumerate(korean_fonts, 1):
            print(f"{i:2d}. {f}")
        
        print()
        print("="*60)
        print("✓ 한글 폰트가 설치되어 있습니다!")
        print()
        print(f"권장 폰트: {korean_fonts[0]}")
        print()
        print("gui_main.py 에서 사용할 폰트:")
        print(f"  → get_korean_font() 함수에서 '{korean_fonts[0]}' 반환")
        print("="*60)
        
    else:
        print()
        print("="*60)
        print("⚠️ 한글 폰트가 설치되어 있지 않습니다!")
        print("="*60)
        print()
        print("해결 방법:")
        print()
        
        sys = platform.system()
        if sys == 'Windows':
            print("1. Windows 제어판 → 글꼴 에서 확인")
            print("2. '맑은 고딕'이 없다면 Windows 업데이트 확인")
            print("3. 나눔고딕 다운로드:")
            print("   https://hangeul.naver.com/2017/nanum")
        
        elif sys == 'Darwin':
            print("1. macOS는 기본적으로 한글 폰트가 설치되어 있어야 합니다")
            print("2. 시스템 설정 → 키보드 → 입력 소스에서 한국어 추가")
        
        elif sys == 'Linux':
            print("터미널에서 실행:")
            print()
            print("  # Ubuntu/Debian")
            print("  sudo apt-get install fonts-nanum")
            print()
            print("  # Fedora")
            print("  sudo dnf install naver-nanum-fonts-common")
            print()
            print("  # Arch Linux")
            print("  sudo pacman -S ttf-nanum")
        
        print()
        print("="*60)
    
    # 테스트 창 표시 (선택사항)
    print()
    test = input("한글 폰트 테스트 창을 띄우시겠습니까? (y/n): ").lower()
    
    if test == 'y' and korean_fonts:
        root.deiconify()
        root.title("한글 폰트 테스트")
        root.geometry("400x300")
        
        tk.Label(
            root,
            text="한글 폰트 테스트",
            font=(korean_fonts[0], 16, 'bold')
        ).pack(pady=20)
        
        tk.Label(
            root,
            text="가나다라마바사아자차카타파하",
            font=(korean_fonts[0], 12)
        ).pack(pady=10)
        
        tk.Label(
            root,
            text="🎓 건설환경공학과 졸업요건 진단기",
            font=(korean_fonts[0], 14)
        ).pack(pady=10)
        
        tk.Button(
            root,
            text="닫기",
            command=root.quit,
            font=(korean_fonts[0], 10)
        ).pack(pady=20)
        
        print()
        print("테스트 창이 열렸습니다.")
        print("한글이 제대로 보이는지 확인하세요!")
        
        root.mainloop()
    
    print()
    print("진단 완료!")


if __name__ == "__main__":
    main()