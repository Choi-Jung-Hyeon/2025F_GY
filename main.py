import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import json
import os
import config
import logic

try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

YONSEI_BLUE = "#003976"
YONSEI_DARK_BLUE = "#002855"
YONSEI_LIGHT_BLUE = "#0066CC"
BUTTON_HOVER_COLOR = "#004A99"


class CourseInputDialog:
    """과목 추가/수정 다이얼로그"""
    def __init__(self, parent, course_data=None):
        self.result = None
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Add/Edit Course")
        self.dialog.geometry("500x300")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # 중앙 배치
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() // 2) - (500 // 2)
        y = (self.dialog.winfo_screenheight() // 2) - (300 // 2)
        self.dialog.geometry(f"500x300+{x}+{y}")
        
        self.create_widgets(course_data)
        
    def create_widgets(self, course_data):
        main_frame = ttk.Frame(self.dialog, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 과목명
        ttk.Label(main_frame, text="Course Name:", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky=tk.W, pady=10)
        self.course_combo = ttk.Combobox(main_frame, width=40, font=("Arial", 10))
        all_courses = []
        for courses_list in config.COMMON_COURSES.values():
            all_courses.extend(courses_list)
        self.course_combo['values'] = sorted(all_courses)
        self.course_combo.grid(row=0, column=1, pady=10, padx=10)
        
        # 학점
        ttk.Label(main_frame, text="Credits:", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky=tk.W, pady=10)
        self.credits_var = tk.StringVar(value="3")
        credits_spin = ttk.Spinbox(main_frame, from_=0.5, to=4, increment=0.5, textvariable=self.credits_var, width=10)
        credits_spin.grid(row=1, column=1, sticky=tk.W, pady=10, padx=10)
        
        # 성적
        ttk.Label(main_frame, text="Grade:", font=("Arial", 10, "bold")).grid(row=2, column=0, sticky=tk.W, pady=10)
        self.grade_combo = ttk.Combobox(main_frame, width=10, font=("Arial", 10))
        self.grade_combo['values'] = config.GRADE_LIST
        self.grade_combo.current(0)
        self.grade_combo.grid(row=2, column=1, sticky=tk.W, pady=10, padx=10)
        
        # 기존 데이터 로드
        if course_data:
            self.course_combo.set(course_data.get('course', ''))
            self.credits_var.set(str(course_data.get('credits', 3)))
            grade = course_data.get('grade', 'A+')
            if grade in config.GRADE_LIST:
                self.grade_combo.set(grade)
        
        # 버튼
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        ok_btn = tk.Button(
            btn_frame,
            text="OK",
            command=self.ok_clicked,
            font=("Arial", 11, "bold"),
            bg=YONSEI_BLUE,
            fg="white",
            padx=20,
            pady=8
        )
        ok_btn.pack(side=tk.LEFT, padx=10)
        
        cancel_btn = tk.Button(
            btn_frame,
            text="Cancel",
            command=self.dialog.destroy,
            font=("Arial", 11),
            bg='#CCCCCC',
            padx=20,
            pady=8
        )
        cancel_btn.pack(side=tk.LEFT, padx=10)
        
    def ok_clicked(self):
        course = self.course_combo.get().strip()
        if not course:
            messagebox.showwarning("Input Error", "Please enter course name!")
            return
        
        try:
            credits = float(self.credits_var.get())
        except ValueError:
            messagebox.showwarning("Input Error", "Invalid credits value!")
            return
        
        grade = self.grade_combo.get()
        
        self.result = {
            'course': course,
            'credits': credits,
            'grade': grade
        }
        self.dialog.destroy()


class GraduationDiagnosisApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Yonsei CE - Comprehensive Academic Diagnosis System")
        self.root.geometry("1100x850")
        self.root.minsize(900, 700)  # 최소 크기 설정
        self.root.resizable(True, True)
        self.root.configure(bg='white')

        # 폰트
        self.title_font = ("Arial", 18, "bold")
        self.subtitle_font = ("Arial", 14, "bold")
        self.normal_font = ("Arial", 10)
        self.small_font = ("Arial", 9)

        self.setup_styles()
        
        # 데이터 구조 (1학년 대상 - 2개 학기)
        self.semesters_data = {
            'Semester 1': [],
            'Semester 2': []
        }
        
        self.save_file = "academic_data.json"
        self.create_widgets()
        self.auto_load_data()
        
    def setup_styles(self):
        style = ttk.Style()
        style.configure('.', font=self.normal_font)
        style.configure('TLabel', font=self.normal_font, background='white')
        style.configure('TFrame', background='white')
        style.configure('TLabelframe', background='white', bordercolor=YONSEI_BLUE)
        style.configure('TLabelframe.Label',
                       font=self.subtitle_font,
                       foreground=YONSEI_BLUE,
                       background='white')
        style.configure('TNotebook', background='white')
        style.configure('TNotebook.Tab', font=("Arial", 10, "bold"))
        
    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(4, weight=1)  # 2번 박스(semester_frame)가 expand
        main_frame.rowconfigure(8, weight=1)  # result_frame도 expand

        # 로고
        if PIL_AVAILABLE:
            try:
                logo_path = "yonsei_logo.png"
                if os.path.exists(logo_path):
                    logo_image = Image.open(logo_path)
                    logo_image = logo_image.resize((80, 80), Image.Resampling.LANCZOS if hasattr(Image, 'Resampling') else Image.ANTIALIAS)
                    self.logo_photo = ImageTk.PhotoImage(logo_image)
                    logo_label = tk.Label(main_frame, image=self.logo_photo, bg='white')
                    logo_label.grid(row=0, column=0, pady=(5, 5))
            except:
                pass

        # 타이틀
        title_label = tk.Label(
            main_frame,
            text="Yonsei University - Civil & Environmental Engineering",
            font=("Arial", 15, "bold"),
            fg=YONSEI_BLUE,
            bg='white'
        )
        title_label.grid(row=1, column=0, pady=(0, 3))
        
        subtitle_label = tk.Label(
            main_frame,
            text="Diagnosis System with GPA Calculator",
            font=("Arial", 11),
            fg=YONSEI_DARK_BLUE,
            bg='white'
        )
        subtitle_label.grid(row=2, column=0, pady=(0, 10))

        # 1. 기본 정보 + 목표 GPA
        info_frame = ttk.LabelFrame(main_frame, text="1. Basic Information & Target GPA", padding="8")
        info_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=3)
        
        ttk.Label(info_frame, text="Name:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.name_entry = ttk.Entry(info_frame, width=20, font=self.normal_font)
        self.name_entry.grid(row=0, column=1, padx=5)
        
        ttk.Label(info_frame, text="Student ID:").grid(row=0, column=2, sticky=tk.W, padx=(20, 5))
        self.id_entry = ttk.Entry(info_frame, width=20, font=self.normal_font)
        self.id_entry.grid(row=0, column=3, padx=5)
        
        ttk.Label(info_frame, text="Target GPA:").grid(row=0, column=4, sticky=tk.W, padx=(20, 5))
        self.target_gpa_var = tk.StringVar(value="3.8")
        target_spin = ttk.Spinbox(info_frame, from_=0.0, to=4.3, increment=0.1, textvariable=self.target_gpa_var, width=8)
        target_spin.grid(row=0, column=5, padx=5)

        # 2. 학기별 과목 입력 (Notebook)
        semester_frame = ttk.LabelFrame(main_frame, text="2. Semester Courses & Grades", padding="8")
        semester_frame.grid(row=4, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=3)
        semester_frame.columnconfigure(0, weight=1)
        semester_frame.rowconfigure(0, weight=1)
        
        self.notebook = ttk.Notebook(semester_frame)
        self.notebook.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.semester_frames = {}
        self.semester_listboxes = {}
        
        for sem_name in self.semesters_data.keys():
            frame = ttk.Frame(self.notebook, padding="10")
            self.notebook.add(frame, text=sem_name)
            
            # Listbox + Scrollbar
            list_frame = ttk.Frame(frame)
            list_frame.pack(fill=tk.BOTH, expand=True)
            
            scrollbar = ttk.Scrollbar(list_frame, orient="vertical")
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            
            listbox = tk.Listbox(
                list_frame,
                font=("Courier New", 9),
                height=12,
                yscrollcommand=scrollbar.set
            )
            listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.config(command=listbox.yview)
            
            self.semester_listboxes[sem_name] = listbox
            
            # 버튼
            btn_frame = ttk.Frame(frame)
            btn_frame.pack(fill=tk.X, pady=(10, 0))
            
            add_btn = tk.Button(
                btn_frame,
                text="Add Course",
                command=lambda s=sem_name: self.add_course(s),
                font=self.normal_font,
                bg=YONSEI_LIGHT_BLUE,
                fg='white',
                padx=10,
                pady=5
            )
            add_btn.pack(side=tk.LEFT, padx=5)
            
            edit_btn = tk.Button(
                btn_frame,
                text="Edit Selected",
                command=lambda s=sem_name: self.edit_course(s),
                font=self.normal_font,
                bg='#4A90E2',
                fg='white',
                padx=10,
                pady=5
            )
            edit_btn.pack(side=tk.LEFT, padx=5)
            
            delete_btn = tk.Button(
                btn_frame,
                text="Delete Selected",
                command=lambda s=sem_name: self.delete_course(s),
                font=self.normal_font,
                bg='#E74C3C',
                fg='white',
                padx=10,
                pady=5
            )
            delete_btn.pack(side=tk.LEFT, padx=5)
            
            self.semester_frames[sem_name] = frame

        # 3. 진로 선택
        career_frame = ttk.LabelFrame(main_frame, text="3. Career Path (Transfer/Double Major)", padding="8")
        career_frame.grid(row=5, column=0, sticky=(tk.W, tk.E), pady=3)
        
        self.career_var = tk.StringVar(value="Major Track")
        careers = ["Major Track", "Urban Planning", "Architecture", "Integrated Design", "Industrial Engineering"]
        for i, career in enumerate(careers):
            rb = ttk.Radiobutton(career_frame, text=career, variable=self.career_var, value=career)
            rb.grid(row=0, column=i, padx=10)

        # 4. 빠른 작업 버튼
        action_frame = ttk.Frame(main_frame)
        action_frame.grid(row=6, column=0, pady=5)

        load_sample_btn = tk.Button(
            action_frame,
            text="Load Sample Data",
            command=self.load_sample_data,
            font=self.normal_font,
            bg='white',
            fg=YONSEI_BLUE,
            relief=tk.RAISED,
            borderwidth=2,
            padx=12,
            pady=6
        )
        load_sample_btn.grid(row=0, column=0, padx=5)

        clear_btn = tk.Button(
            action_frame,
            text="Clear All",
            command=self.clear_all_data,
            font=self.normal_font,
            bg='white',
            fg='#CC0000',
            relief=tk.RAISED,
            borderwidth=2,
            padx=12,
            pady=6
        )
        clear_btn.grid(row=0, column=1, padx=5)

        save_btn = tk.Button(
            action_frame,
            text="Save Data",
            command=self.save_data,
            font=self.normal_font,
            bg=YONSEI_LIGHT_BLUE,
            fg='white',
            relief=tk.RAISED,
            borderwidth=2,
            padx=12,
            pady=6
        )
        save_btn.grid(row=0, column=2, padx=5)

        # 5. 진단 버튼
        diagnose_btn = tk.Button(
            main_frame,
            text="RUN COMPREHENSIVE DIAGNOSIS",
            command=self.run_diagnosis,
            font=("Arial", 13, "bold"),
            bg=YONSEI_BLUE,
            fg="white",
            height=2,
            relief=tk.RAISED,
            borderwidth=3,
            cursor="hand2",
            activebackground=BUTTON_HOVER_COLOR
        )
        diagnose_btn.grid(row=7, column=0, pady=5, sticky=(tk.W, tk.E))

        # 6. 결과 표시
        result_frame = ttk.LabelFrame(main_frame, text="Diagnosis Results", padding="8")
        result_frame.grid(row=8, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=3)
        result_frame.columnconfigure(0, weight=1)
        result_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(8, weight=2)
        
        self.result_text = scrolledtext.ScrolledText(
            result_frame,
            width=100,
            height=18,
            font=("Courier New", 8),
            wrap=tk.WORD,
            bg='#F8F9FA'
        )
        self.result_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

    def refresh_semester_display(self, semester_name):
        """학기 리스트박스 새로고침"""
        listbox = self.semester_listboxes[semester_name]
        listbox.delete(0, tk.END)
        
        courses = self.semesters_data[semester_name]
        for item in courses:
            display_text = f"{item['course']:45s} | {item['credits']:4.1f} cr | {item['grade']:3s}"
            listbox.insert(tk.END, display_text)
    
    def add_course(self, semester_name):
        """과목 추가"""
        dialog = CourseInputDialog(self.root)
        self.root.wait_window(dialog.dialog)
        
        if dialog.result:
            self.semesters_data[semester_name].append(dialog.result)
            self.refresh_semester_display(semester_name)
    
    def edit_course(self, semester_name):
        """과목 수정"""
        listbox = self.semester_listboxes[semester_name]
        selection = listbox.curselection()
        
        if not selection:
            messagebox.showwarning("No Selection", "Please select a course to edit!")
            return
        
        idx = selection[0]
        current_data = self.semesters_data[semester_name][idx]
        
        dialog = CourseInputDialog(self.root, current_data)
        self.root.wait_window(dialog.dialog)
        
        if dialog.result:
            self.semesters_data[semester_name][idx] = dialog.result
            self.refresh_semester_display(semester_name)
    
    def delete_course(self, semester_name):
        """과목 삭제"""
        listbox = self.semester_listboxes[semester_name]
        selection = listbox.curselection()
        
        if not selection:
            messagebox.showwarning("No Selection", "Please select a course to delete!")
            return
        
        idx = selection[0]
        course_name = self.semesters_data[semester_name][idx]['course']
        
        if messagebox.askyesno("Confirm Delete", f"Delete '{course_name}'?"):
            del self.semesters_data[semester_name][idx]
            self.refresh_semester_display(semester_name)
    
    def load_sample_data(self):
        """샘플 데이터 로드"""
        self.clear_all_data()
        
        self.name_entry.insert(0, config.STUDENT_SAMPLE_DATA['name'])
        self.id_entry.insert(0, config.STUDENT_SAMPLE_DATA['student_id'])
        self.target_gpa_var.set(str(config.STUDENT_SAMPLE_DATA['target_gpa']))
        
        for sem_name, courses in config.STUDENT_SAMPLE_DATA['semesters'].items():
            self.semesters_data[sem_name] = [course.copy() for course in courses]
            self.refresh_semester_display(sem_name)
        
        messagebox.showinfo("Success", "Sample data loaded successfully!")
    
    def clear_all_data(self):
        """모든 데이터 초기화"""
        self.name_entry.delete(0, tk.END)
        self.id_entry.delete(0, tk.END)
        self.target_gpa_var.set("3.8")

        # Only clear semesters that have corresponding listboxes
        for sem_name in self.semester_listboxes.keys():
            self.semesters_data[sem_name] = []
            self.refresh_semester_display(sem_name)
    
    def save_data(self):
        """데이터 저장"""
        data = {
            'name': self.name_entry.get().strip(),
            'student_id': self.id_entry.get().strip(),
            'target_gpa': float(self.target_gpa_var.get()),
            'career_path': self.career_var.get(),
            'semesters': self.semesters_data
        }
        
        try:
            with open(self.save_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            messagebox.showinfo("Success", f"Data saved to {self.save_file}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save:\n{str(e)}")
    
    def auto_load_data(self):
        """자동 로드"""
        if not os.path.exists(self.save_file):
            return

        try:
            with open(self.save_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            self.name_entry.insert(0, data.get('name', ''))
            self.id_entry.insert(0, data.get('student_id', ''))
            self.target_gpa_var.set(str(data.get('target_gpa', 3.8)))
            self.career_var.set(data.get('career_path', 'Major Track'))

            # Only load semesters that have corresponding listboxes
            loaded_semesters = data.get('semesters', {})
            for sem_name in self.semester_listboxes.keys():
                if sem_name in loaded_semesters:
                    self.semesters_data[sem_name] = loaded_semesters[sem_name]
                    self.refresh_semester_display(sem_name)

            self.result_text.insert(1.0, "[INFO] Previous data loaded automatically.\n\n")
        except:
            pass
    
    def run_diagnosis(self):
        """진단 실행"""
        name = self.name_entry.get().strip()
        student_id = self.id_entry.get().strip()
        
        if not name or not student_id:
            messagebox.showwarning("Input Error", "Please enter name and student ID!")
            return
        
        # 최소 1개 과목 확인
        has_courses = any(len(courses) > 0 for courses in self.semesters_data.values())
        if not has_courses:
            messagebox.showwarning("No Data", "Please add at least one course!")
            return
        
        try:
            target_gpa = float(self.target_gpa_var.get())
        except ValueError:
            target_gpa = None
        
        target_major = self.career_var.get()
        
        # 진단 실행
        result = logic.generate_comprehensive_report(
            name, student_id, self.semesters_data, target_gpa, target_major
        )
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, result)
        
        # 전공기초 경고 (팝업 대신 결과 텍스트 상단에 추가)
        all_courses = []
        for courses in self.semesters_data.values():
            all_courses.extend(courses)
        
        major_ok, _ = logic.check_major_foundation(all_courses)
        if not major_ok:
            warning_msg = (
                "="*70 + "\n"
                "⚠️  CRITICAL WARNING - MAJOR FOUNDATION NOT TAKEN!\n"
                "="*70 + "\n\n"
                f"Dear {name},\n\n"
                f"You have NOT taken any Major Foundation course!\n"
                f"You MUST complete at least ONE before Sophomore year:\n\n"
                f"  • Social Environment Megastructure Planning\n"
                f"  • Engineering Basic Design\n\n"
                f"This is REQUIRED for advancement!\n\n"
                "="*70 + "\n\n"
            )
            result = warning_msg + result


def main():
    root = tk.Tk()
    app = GraduationDiagnosisApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()