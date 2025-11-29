"""
건설환경공학과 졸업요건 진단 프로그램 (GUI 버전)
작성자: 이가영 (25학번)
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import platform
import config
import logic


def get_korean_font():
    """운영체제별 한글 폰트 자동 선택"""
    system = platform.system()
    
    if system == 'Windows':
        # Windows 한글 폰트 우선순위
        fonts = ['맑은 고딕', 'Malgun Gothic', 'Gulim', 'Dotum']
    elif system == 'Darwin':  # macOS
        fonts = ['AppleGothic', 'AppleSDGothicNeo', 'NanumGothic']
    else:  # Linux
        fonts = ['NanumGothic', 'UnDotum', 'NanumBarunGothic']
    
    # 사용 가능한 첫 번째 폰트 반환 (기본값: 첫 번째)
    return fonts[0]


class GraduationDiagnosisApp:
    """졸업요건 진단 GUI 애플리케이션"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("연세대학교 사회환경시스템공학과 1학년 진단기")
        self.root.geometry("800x700")
        self.root.resizable(False, False)
        
        # 한글 폰트 설정
        self.korean_font = get_korean_font()
        self.title_font = (self.korean_font, 16, "bold")
        self.normal_font = (self.korean_font, 10)
        self.button_font = (self.korean_font, 14, "bold")
        
        # ttk 스타일 설정 (한글 폰트 적용)
        style = ttk.Style()
        style.configure('.', font=self.normal_font)
        style.configure('TLabel', font=self.normal_font)
        style.configure('TButton', font=self.normal_font)
        style.configure('TCheckbutton', font=self.normal_font)
        style.configure('TRadiobutton', font=self.normal_font)
        style.configure('TLabelframe.Label', font=self.normal_font)
        
        # 체크박스 상태를 저장할 딕셔너리
        self.course_vars = {}
        
        # GUI 구성
        self.create_widgets()
        
    def create_widgets(self):
        """모든 위젯 생성 및 배치"""
        
        # 메인 프레임 (여백 추가)
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 1. 타이틀
        title_label = ttk.Label(
            main_frame, 
            text="🎓 건설환경공학과 새내기 졸업요건 진단기",
            font=self.title_font
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # 2. 기본 정보 입력 섹션
        info_frame = ttk.LabelFrame(main_frame, text="1. 기본 정보", padding="10")
        info_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(info_frame, text="이름:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.name_entry = ttk.Entry(info_frame, width=20)
        self.name_entry.grid(row=0, column=1, padx=5)
        self.name_entry.insert(0, "이가영")  # 기본값
        
        ttk.Label(info_frame, text="학번:").grid(row=0, column=2, sticky=tk.W, padx=5)
        self.id_entry = ttk.Entry(info_frame, width=20)
        self.id_entry.grid(row=0, column=3, padx=5)
        self.id_entry.insert(0, "2025")  # 기본값
        
        # 3. 과목 선택 섹션 (스크롤 가능)
        course_frame = ttk.LabelFrame(main_frame, text="2. 수강한 과목 선택 (체크)", padding="10")
        course_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # 스크롤 가능한 캔버스 생성
        canvas = tk.Canvas(course_frame, height=200)
        scrollbar = ttk.Scrollbar(course_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # 주요 과목 리스트 생성 (config에서 가져오기)
        all_courses = self.get_all_courses_list()
        
        # 체크박스를 3열로 배치
        row = 0
        col = 0
        for course in all_courses:
            var = tk.BooleanVar()
            self.course_vars[course] = var
            
            cb = ttk.Checkbutton(
                scrollable_frame, 
                text=course, 
                variable=var,
                width=25
            )
            cb.grid(row=row, column=col, sticky=tk.W, padx=5, pady=2)
            
            col += 1
            if col > 2:  # 3열로 배치
                col = 0
                row += 1
        
        canvas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # 4. 진로 선택 섹션
        career_frame = ttk.LabelFrame(main_frame, text="3. 진로 선택 (전과/복전 희망 시)", padding="10")
        career_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        self.career_var = tk.StringVar(value="전공심화")
        
        careers = ["전공심화", "도시공학", "건축공학", "통합디자인"]
        for i, career in enumerate(careers):
            rb = ttk.Radiobutton(
                career_frame, 
                text=career, 
                variable=self.career_var, 
                value=career
            )
            rb.grid(row=0, column=i, padx=10)
        
        # 5. 빠른 선택 버튼들
        quick_frame = ttk.Frame(main_frame)
        quick_frame.grid(row=4, column=0, columnspan=2, pady=5)
        
        ttk.Button(
            quick_frame, 
            text="📋 내 수강이력 불러오기", 
            command=self.load_my_courses
        ).grid(row=0, column=0, padx=5)
        
        ttk.Button(
            quick_frame, 
            text="🗑️ 전체 선택 해제", 
            command=self.clear_all_courses
        ).grid(row=0, column=1, padx=5)
        
        # 6. 진단 실행 버튼 (크고 눈에 띄게)
        diagnose_btn = tk.Button(
            main_frame,
            text="🚀 졸업 요건 진단하기",
            command=self.run_diagnosis,
            font=self.button_font,
            bg="#4472C4",
            fg="white",
            height=2,
            cursor="hand2"
        )
        diagnose_btn.grid(row=5, column=0, columnspan=2, pady=15, sticky=(tk.W, tk.E))
        
        # 7. 결과 표시 영역
        result_frame = ttk.LabelFrame(main_frame, text="📊 진단 결과", padding="10")
        result_frame.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        self.result_text = scrolledtext.ScrolledText(
            result_frame, 
            width=85, 
            height=12,
            font=self.normal_font,
            wrap=tk.WORD
        )
        self.result_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
    def get_all_courses_list(self):
        """config에서 주요 과목 리스트 가져오기"""
        courses = set()
        
        # BSM 과목들
        courses.update(config.BSM_MATH)
        courses.update(config.BSM_SCIENCE)
        courses.update(config.BSM_INFO)
        
        # 전공기초
        courses.update(config.MAJOR_FOUNDATION)
        
        # 필수교양
        for options in config.REQUIRED_GENERAL.values():
            courses.update(options)
        
        # 기타 주요 과목 추가
        courses.update(['RC101', '통합디자인기초', '패션일러스트레이션', '사회환경메가스트럭처기획'])
        
        return sorted(courses)  # 알파벳 순으로 정렬
    
    def load_my_courses(self):
        """가영 학생의 실제 수강 이력 자동 체크"""
        # 모든 체크 해제
        self.clear_all_courses()
        
        # config에서 가영 학생 데이터 가져오기
        my_courses = []
        for courses in config.STUDENT_DATA['courses'].values():
            my_courses.extend(courses)
        
        # 해당 과목들 체크
        for course in my_courses:
            if course in self.course_vars:
                self.course_vars[course].set(True)
        
        messagebox.showinfo("알림", "이가영 학생의 수강 이력을 불러왔습니다!")
    
    def clear_all_courses(self):
        """모든 과목 체크 해제"""
        for var in self.course_vars.values():
            var.set(False)
    
    def run_diagnosis(self):
        """진단 실행 버튼 클릭 시 호출"""
        # 입력값 가져오기
        name = self.name_entry.get().strip()
        student_id = self.id_entry.get().strip()
        
        # 유효성 검사
        if not name or not student_id:
            messagebox.showwarning("입력 오류", "이름과 학번을 모두 입력해주세요!")
            return
        
        # 선택된 과목 리스트 생성
        selected_courses = [
            course for course, var in self.course_vars.items() 
            if var.get()
        ]
        
        if not selected_courses:
            messagebox.showwarning("선택 오류", "수강한 과목을 최소 1개 이상 선택해주세요!")
            return
        
        # 진로 선택
        target_major = self.career_var.get()
        
        # 진단 실행 (logic 모듈 사용)
        result = logic.generate_diagnosis(name, student_id, selected_courses, target_major)
        
        # 결과 표시
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, result)
        
        # 전공기초 미이수 시 추가 경고 팝업
        if not any(course in selected_courses for course in config.MAJOR_FOUNDATION):
            messagebox.showwarning(
                "🚨 중요 경고",
                f"{name}님!\n\n"
                "🚨 전공기초 과목을 하나도 수강하지 않으셨습니다! 🚨\n\n"
                "다음 중 1개는 필수입니다:\n"
                "• 사회환경메가스트럭처기획\n"
                "• 공학기초설계\n\n"
                "2학년 진급 전 반드시 이수하세요!"
            )


def main():
    """프로그램 시작점"""
    root = tk.Tk()
    app = GraduationDiagnosisApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()