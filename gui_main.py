"""
Civil and Environmental Engineering Graduation Requirements Diagnosis Program (GUI Version)
Author: Lee Gayoung (Class of 2025)
Features: Yonsei Royal Blue Theme, Category Grouping, JSON Save/Load
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import json
import os
import config
import logic


# Yonsei University Colors
YONSEI_BLUE = "#003976"  # Royal Blue
YONSEI_DARK_BLUE = "#002855"
YONSEI_LIGHT_BLUE = "#0066CC"
BUTTON_HOVER_COLOR = "#004A99"


class GraduationDiagnosisApp:
    """Graduation Requirements Diagnosis GUI Application"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Yonsei University - Civil & Environmental Engineering Freshman Diagnosis System")
        self.root.geometry("1050x1000")
        self.root.resizable(True, True)
        
        # Set color theme
        self.root.configure(bg='white')
        
        # Font settings (English-friendly)
        self.title_font = ("Arial", 18, "bold")
        self.subtitle_font = ("Arial", 14, "bold")
        self.normal_font = ("Arial", 10)
        self.button_font = ("Arial", 12, "bold")
        self.small_font = ("Arial", 9)
        
        # Configure ttk styles with Yonsei theme
        self.setup_styles()
        
        # Dictionary to store checkbox states
        self.course_vars = {}
        
        # JSON save file path
        self.save_file = "saved_courses.json"
        
        # Create GUI
        self.create_widgets()
        
        # Auto-load saved data if exists
        self.auto_load_saved_data()
        
    def setup_styles(self):
        """Setup ttk styles with Yonsei Royal Blue theme"""
        style = ttk.Style()
        
        # Configure default styles
        style.configure('.', font=self.normal_font)
        style.configure('TLabel', font=self.normal_font, background='white')
        style.configure('TFrame', background='white')
        
        # LabelFrame style with Yonsei Blue
        style.configure('TLabelframe', background='white', bordercolor=YONSEI_BLUE)
        style.configure('TLabelframe.Label', 
                       font=self.subtitle_font, 
                       foreground=YONSEI_BLUE,
                       background='white')
        
        # Button style
        style.configure('TButton', font=self.normal_font)
        
        # Checkbutton style
        style.configure('TCheckbutton', font=self.small_font, background='white')
        
        # Radiobutton style
        style.configure('TRadiobutton', font=self.normal_font, background='white')
        
    def create_widgets(self):
        """Create and arrange all widgets"""
        
        # Main frame with padding
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 1. Title Label (Large, Royal Blue)
        title_label = tk.Label(
            main_frame,
            text="Yonsei University",
            font=("Arial", 16, "bold"),
            fg=YONSEI_BLUE,
            bg='white'
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 5))
        
        subtitle_label = tk.Label(
            main_frame,
            text="Civil & Environmental Engineering - Freshman Diagnosis System",
            font=self.subtitle_font,
            fg=YONSEI_DARK_BLUE,
            bg='white'
        )
        subtitle_label.grid(row=1, column=0, columnspan=2, pady=(0, 15))
        
        # 2. Basic Information Section
        info_frame = ttk.LabelFrame(main_frame, text="1. Basic Information", padding="15")
        info_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(info_frame, text="Name:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.name_entry = ttk.Entry(info_frame, width=25, font=self.normal_font)
        self.name_entry.grid(row=0, column=1, padx=5)
        self.name_entry.insert(0, "Lee Gayoung")
        
        ttk.Label(info_frame, text="Student ID:").grid(row=0, column=2, sticky=tk.W, padx=5)
        self.id_entry = ttk.Entry(info_frame, width=25, font=self.normal_font)
        self.id_entry.grid(row=0, column=3, padx=5)
        self.id_entry.insert(0, "2025")
        
        # 3. Course Selection Section (Categorized with Grouping)
        course_main_frame = ttk.LabelFrame(main_frame, text="2. Select Completed Courses (Check)", padding="15")
        course_main_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Create scrollable canvas
        canvas = tk.Canvas(course_main_frame, height=400, bg='white', highlightthickness=0)
        scrollbar = ttk.Scrollbar(course_main_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Create categorized checkboxes using LabelFrame grouping
        self.create_categorized_checkboxes(scrollable_frame)
        
        canvas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # 4. Career Path Selection
        career_frame = ttk.LabelFrame(main_frame, text="3. Career Path (for Transfer/Double Major)", padding="15")
        career_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        self.career_var = tk.StringVar(value="Major Track")
        
        careers = ["Major Track", "Urban Planning", "Architecture", "Integrated Design"]
        for i, career in enumerate(careers):
            rb = ttk.Radiobutton(
                career_frame,
                text=career,
                variable=self.career_var,
                value=career
            )
            rb.grid(row=0, column=i, padx=15)
        
        # 5. Quick Action Buttons
        quick_frame = ttk.Frame(main_frame)
        quick_frame.grid(row=5, column=0, columnspan=2, pady=10)
        
        # Load Sample Data Button
        load_btn = tk.Button(
            quick_frame,
            text="Load Sample Data",
            command=self.load_sample_courses,
            font=self.normal_font,
            bg='white',
            fg=YONSEI_BLUE,
            relief=tk.RAISED,
            borderwidth=2,
            padx=10,
            pady=5,
            cursor="hand2"
        )
        load_btn.grid(row=0, column=0, padx=5)
        
        # Clear All Button
        clear_btn = tk.Button(
            quick_frame,
            text="Clear All",
            command=self.clear_all_courses,
            font=self.normal_font,
            bg='white',
            fg='#CC0000',
            relief=tk.RAISED,
            borderwidth=2,
            padx=10,
            pady=5,
            cursor="hand2"
        )
        clear_btn.grid(row=0, column=1, padx=5)
        
        # Save Button (NEW FEATURE)
        save_btn = tk.Button(
            quick_frame,
            text="Save Progress",
            command=self.save_courses,
            font=self.normal_font,
            bg=YONSEI_LIGHT_BLUE,
            fg='white',
            relief=tk.RAISED,
            borderwidth=2,
            padx=10,
            pady=5,
            cursor="hand2"
        )
        save_btn.grid(row=0, column=2, padx=5)
        
        # 6. Main Diagnosis Button (Large, Eye-catching with Royal Blue)
        diagnose_btn = tk.Button(
            main_frame,
            text="RUN GRADUATION REQUIREMENTS DIAGNOSIS",
            command=self.run_diagnosis,
            font=("Arial", 14, "bold"),
            bg=YONSEI_BLUE,
            fg="white",
            height=2,
            relief=tk.RAISED,
            borderwidth=3,
            cursor="hand2",
            activebackground=BUTTON_HOVER_COLOR,
            activeforeground="white"
        )
        diagnose_btn.grid(row=6, column=0, columnspan=2, pady=15, sticky=(tk.W, tk.E))
        
        # 7. Results Display Area
        result_frame = ttk.LabelFrame(main_frame, text="Diagnosis Results", padding="15")
        result_frame.grid(row=7, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        self.result_text = scrolledtext.ScrolledText(
            result_frame,
            width=100,
            height=20,
            font=("Courier New", 9),
            wrap=tk.WORD,
            bg='#F8F9FA',
            relief=tk.SUNKEN,
            borderwidth=2
        )
        self.result_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
    def create_categorized_checkboxes(self, parent_frame):
        """Create checkboxes organized by categories using LabelFrames"""
        
        # Use COURSE_CATEGORIES from config
        categories = config.COURSE_CATEGORIES
        
        row = 0
        for category_name, courses in categories.items():
            # Create a LabelFrame for each category
            category_frame = ttk.LabelFrame(
                parent_frame,
                text=category_name,
                padding="10"
            )
            category_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5, padx=5)
            
            # Add checkboxes for courses in this category
            course_row = 0
            course_col = 0
            
            for course in sorted(courses):
                var = tk.BooleanVar()
                self.course_vars[course] = var
                
                cb = ttk.Checkbutton(
                    category_frame,
                    text=course,
                    variable=var,
                    width=35
                )
                cb.grid(row=course_row, column=course_col, sticky=tk.W, padx=5, pady=2)
                
                course_col += 1
                if course_col > 2:  # 3 columns
                    course_col = 0
                    course_row += 1
            
            row += 1
    
    def load_sample_courses(self):
        """Load sample student course history (Lee Gayoung)"""
        self.clear_all_courses()
        
        # Get sample data from config
        sample_courses = []
        for courses in config.STUDENT_DATA['courses'].values():
            sample_courses.extend(courses)
        
        # Check corresponding checkboxes
        for course in sample_courses:
            if course in self.course_vars:
                self.course_vars[course].set(True)
        
        messagebox.showinfo("Info", "Sample course data loaded successfully!")
    
    def clear_all_courses(self):
        """Clear all course selections"""
        for var in self.course_vars.values():
            var.set(False)
    
    def save_courses(self):
        """Save current course selections to JSON file (NEW FEATURE)"""
        selected_courses = [
            course for course, var in self.course_vars.items()
            if var.get()
        ]
        
        if not selected_courses:
            messagebox.showwarning("Warning", "No courses selected to save!")
            return
        
        data = {
            'name': self.name_entry.get().strip(),
            'student_id': self.id_entry.get().strip(),
            'career_path': self.career_var.get(),
            'selected_courses': selected_courses
        }
        
        try:
            with open(self.save_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            
            messagebox.showinfo(
                "Success",
                f"Course data saved successfully!\n\n"
                f"File: {self.save_file}\n"
                f"Courses saved: {len(selected_courses)}"
            )
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save data:\n{str(e)}")
    
    def auto_load_saved_data(self):
        """Automatically load saved data when program starts (NEW FEATURE)"""
        if not os.path.exists(self.save_file):
            return
        
        try:
            with open(self.save_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Load basic info
            self.name_entry.delete(0, tk.END)
            self.name_entry.insert(0, data.get('name', ''))
            
            self.id_entry.delete(0, tk.END)
            self.id_entry.insert(0, data.get('student_id', ''))
            
            # Load career path
            self.career_var.set(data.get('career_path', 'Major Track'))
            
            # Load selected courses
            for course in data.get('selected_courses', []):
                if course in self.course_vars:
                    self.course_vars[course].set(True)
            
            # Show notification
            self.result_text.insert(1.0, 
                f"[INFO] Previously saved data loaded automatically.\n"
                f"        ({len(data.get('selected_courses', []))} courses loaded)\n\n"
                f"You can modify selections and run diagnosis.\n"
                f"{'-'*50}\n\n"
            )
            
        except Exception as e:
            # Silently fail if there's an error loading
            pass
    
    def run_diagnosis(self):
        """Execute diagnosis when button clicked"""
        # Get input values
        name = self.name_entry.get().strip()
        student_id = self.id_entry.get().strip()
        
        # Validation
        if not name or not student_id:
            messagebox.showwarning("Input Error", "Please enter both Name and Student ID!")
            return
        
        # Get selected courses
        selected_courses = [
            course for course, var in self.course_vars.items()
            if var.get()
        ]
        
        if not selected_courses:
            messagebox.showwarning("Selection Error", "Please select at least 1 course!")
            return
        
        # Get career path
        target_major = self.career_var.get()
        
        # Run diagnosis (using logic module)
        result = logic.generate_diagnosis(name, student_id, selected_courses, target_major)
        
        # Display results
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, result)
        
        # Additional warning popup if major foundation course not taken
        if not any(course in selected_courses for course in config.MAJOR_FOUNDATION):
            messagebox.showwarning(
                "CRITICAL WARNING",
                f"{name}!\n\n"
                f"*** YOU HAVE NOT TAKEN ANY MAJOR FOUNDATION COURSES! ***\n\n"
                f"You MUST take at least ONE of the following:\n"
                f"- Social Environment Megastructure Planning\n"
                f"- Engineering Basic Design\n\n"
                f"Please complete this before entering Sophomore year!"
            )


def main():
    """Program entry point"""
    root = tk.Tk()
    app = GraduationDiagnosisApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()