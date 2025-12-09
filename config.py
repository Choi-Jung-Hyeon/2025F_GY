# ========== 성적 등급 시스템 ==========
GRADE_POINTS = {
    'A+': 4.5, 'A0': 4.0, 'A-': 3.7,
    'B+': 3.3, 'B0': 3.0, 'B-': 2.7,
    'C+': 2.3, 'C0': 2.0, 'C-': 1.7,
    'D+': 1.3, 'D0': 1.0, 'D-': 0.7,
    'F': 0.0,
    'P': None,  # Pass (학점 계산 제외)
    'NP': None  # Non-Pass (학점 계산 제외)
}

GRADE_LIST = ['A+', 'A0', 'A-', 'B+', 'B0', 'B-', 'C+', 'C0', 'C-', 'D+', 'D0', 'D-', 'F', 'P']

# ========== 전공기초 과목 ==========
MAJOR_FOUNDATION = {
    'Social Environment Megastructure Planning',
    'Engineering Basic Design'
}

# 한글명 매핑 (입력 편의성)
KOREAN_COURSE_NAMES = {
    '공학물리학및실험(1)': 'Engineering Physics and Lab(1)',
    '공학물리학및실험(2)': 'Engineering Physics and Lab(2)',
    '공학생물학및실험(1)': 'Engineering Biology and Lab(1)',
    '공학생물학및실험(2)': 'Engineering Biology and Lab(2)',
    '공학수학(1)': 'Engineering Mathematics(1)',
    '공학수학(2)': 'Engineering Mathematics(2)',
    '공학수학(3)': 'Engineering Mathematics(3)',
    '공학수학(4)': 'Engineering Mathematics(4)',
    '선형대수': 'Linear Algebra',
    '미분방정식': 'Differential Equations',
    '확률및통계': 'Probability and Statistics',
    '공학정보처리': 'Engineering Information Processing',
    '컴퓨터프로그래밍': 'Computer Programming',
    '데이터사이언스개론': 'Introduction to Data Science',
    '사회환경메가스트럭처기획': 'Social Environment Megastructure Planning',
    '공학기초설계': 'Engineering Basic Design',
    '글쓰기': 'Writing',
    '대학영어': 'College English',
    '기독교와현대사회': 'Christianity and Modern Society',
    '기독교의이해': 'Understanding Christianity',
    '채플': 'Chapel',
    'RC101': 'RC101',
    '통합디자인기초': 'Integrated Design Basics',
    '사회참여': 'Social Participation'
}

# ========== BSM (공학기초) 과목 ==========
BSM_MATH = {
    'Engineering Mathematics(1)', 'Engineering Mathematics(2)',
    'Engineering Mathematics(3)', 'Engineering Mathematics(4)',
    'Linear Algebra', 'Differential Equations', 'Probability and Statistics'
}

BSM_SCIENCE = {
    'Engineering Physics and Lab(1)', 'Engineering Physics and Lab(2)',
    'Engineering Chemistry and Lab(1)', 'Engineering Chemistry and Lab(2)',
    'Engineering Biology and Lab(1)', 'Engineering Biology and Lab(2)'
}

BSM_INFO = {
    'Engineering Information Processing',
    'Computer Programming',
    'Introduction to Data Science'
}

# ========== 교양필수 과목 ==========
REQUIRED_GENERAL = {
    'Writing': ['Writing', 'Advanced Writing'],
    'English': ['College English', 'Advanced English'],
    'Christianity': ['Christianity and Modern Society', 'Understanding Christianity', 'Faith and Learning']
}

# ========== 대학교양 카테고리 ==========
UNIVERSITY_GENERAL = {
    'Literature and Arts': [],
    'Values and Ethics': [],
    'Nation and Society': [],
    'Region and World': []
}

# ========== 앞으로 들어야 할 과목 ==========
FUTURE_COURSES = {
    'General Foundation': {
        'Understanding Christianity': 3,
        'Chapel': 0.5  # 2학기분
    },
    'University General': {
        'Literature and Arts (1 course)': 3,
        'Values and Ethics (1 course)': 3,
        'Nation and Society (1 course)': 3,
        'Region and World (1 course)': 3
    },
    'Advanced Math': {
        'Engineering Mathematics(3)': 3,
        'Engineering Mathematics(4)': 3
    },
    'Major Foundation Advanced': {
        'Linear Algebra with Applications': 3,
        'Numerical Analysis': 3,
        'Linear Algebra': 3,
        'Note': 'Choose 1 of the above'
    },
    'Major Required': {
        'Comprehensive Design of Social Infrastructure Systems': 3
    },
    'Major Elective': {
        'Note': '18+ courses based on your interests and career path'
    }
}

# ========== 2학년 필수 과목 ==========
SOPHOMORE_REQUIRED = {
    'Semester 1': {
        'Statics': 3,
        'Note': 'REQUIRED! Without this, you cannot take Materials Mechanics in Semester 2'
    },
    'Semester 2': {
        'Fluid Mechanics': 3
    }
}

# ========== 전과/복전 필수과목 ==========
TRANSFER_REQUIRED = {
    'Urban Planning': {
        'Urban Planning Theory': 3,
        'Urban Design': 3,
        'Transportation Engineering': 3
    },
    'Architecture': {
        'Architectural Structure': 3,
        'Architectural Planning': 3,
        'Construction Management': 3
    },
    'Integrated Design': {
        'Integrated Design Basics': 3,
        'Design Studio': 3,
        'Design Thinking': 3
    },
    'Industrial Engineering': {
        'Introduction to Industrial Engineering': 3,
        'Operations Research(1)': 3,
        'Operations Research(2)': 3,
        'Production Management': 3,
        'Quality Management': 3,
        'Engineering Statistics': 3,
        'Simulation': 3,
        'Note': 'Total 36+ credits required for double major'
    }
}

# ========== 샘플 데이터 (성적 포함) ==========
STUDENT_SAMPLE_DATA = {
    'name': 'Student A',
    'student_id': '2025123456',
    'target_gpa': 3.8,
    'semesters': {
        'Semester 1': [
            {'course': 'Engineering Physics and Lab(1)', 'credits': 4, 'grade': 'B0'},
            {'course': 'Social Environment Megastructure Planning', 'credits': 3, 'grade': 'P'},
            {'course': 'Engineering Biology and Lab(1)', 'credits': 4, 'grade': 'B+'},
            {'course': 'University General (Region and World)', 'credits': 3, 'grade': 'A+'},
            {'course': 'Engineering Mathematics(1)', 'credits': 3, 'grade': 'B+'},
            {'course': 'Writing', 'credits': 3, 'grade': 'A+'},
            {'course': 'Social Participation', 'credits': 1, 'grade': 'P'},
            {'course': 'Chapel', 'credits': 0.5, 'grade': 'P'}
        ],
        'Semester 2': [
            {'course': 'Engineering Physics and Lab(2)', 'credits': 4, 'grade': 'B0'},
            {'course': 'Engineering Biology and Lab(2)', 'credits': 4, 'grade': 'A0'},
            {'course': 'Engineering Mathematics(2)', 'credits': 3, 'grade': 'B+'},
            {'course': 'Engineering Information Processing', 'credits': 3, 'grade': 'A0'},
            {'course': 'University General (Language and Expression)', 'credits': 3, 'grade': 'A0'},
            {'course': 'Chapel', 'credits': 0.5, 'grade': 'P'}
        ]
    }
}

# ========== 과목별 학점 정보 ==========
COURSE_CREDITS = {
    # Math
    'Engineering Mathematics(1)': 3, 'Engineering Mathematics(2)': 3,
    'Engineering Mathematics(3)': 3, 'Engineering Mathematics(4)': 3,
    'Linear Algebra': 3, 'Differential Equations': 3,
    'Probability and Statistics': 3,
    
    # Science (with Lab)
    'Engineering Physics and Lab(1)': 4, 'Engineering Physics and Lab(2)': 4,
    'Engineering Chemistry and Lab(1)': 4, 'Engineering Chemistry and Lab(2)': 4,
    'Engineering Biology and Lab(1)': 4, 'Engineering Biology and Lab(2)': 4,
    
    # Information
    'Engineering Information Processing': 3,
    'Computer Programming': 3,
    'Introduction to Data Science': 3,
    
    # Major Foundation
    'Social Environment Megastructure Planning': 3,
    'Engineering Basic Design': 3,
    
    # General Education
    'Writing': 3, 'Advanced Writing': 3,
    'College English': 2, 'Advanced English': 2,
    'Christianity and Modern Society': 3,
    'Understanding Christianity': 3,
    'Faith and Learning': 3,
    
    # Others
    'RC101': 1, 'Social Participation': 1,
    'Integrated Design Basics': 3,
    'Chapel': 0.5,
    'University General (Region and World)': 3,
    'University General (Language and Expression)': 3,
    'University General (Literature and Arts)': 3,
    'University General (Values and Ethics)': 3,
    'University General (Nation and Society)': 3,
}

DEFAULT_CREDIT = 3

# ========== BSM 권장 학점 ==========
BSM_RECOMMENDED = {
    'Math': 6,      # Engineering Mathematics(1), (2)
    'Science': 6,   # Choose 2 from Physics/Chemistry/Biology
    'Info': 3       # Engineering Information Processing
}

# ========== 졸업 학점 요건 ==========
GRADUATION_CREDITS = {
    'Major': 65,
    'General': 39,
    'Total': 130
}

# ========== 재수강 추천 기준 ==========
RETAKE_THRESHOLD = 3.0  # B0 이하 과목 재수강 추천

# ========== GUI 카테고리 ==========
COMMON_COURSES = {
    'BSM - Mathematics': [
        'Engineering Mathematics(1)',
        'Engineering Mathematics(2)',
        'Linear Algebra'
    ],
    'BSM - Science': [
        'Engineering Physics and Lab(1)',
        'Engineering Physics and Lab(2)',
        'Engineering Chemistry and Lab(1)',
        'Engineering Chemistry and Lab(2)',
        'Engineering Biology and Lab(1)',
        'Engineering Biology and Lab(2)'
    ],
    'BSM - Information': [
        'Engineering Information Processing',
        'Computer Programming',
        'Introduction to Data Science'
    ],
    'Major Foundation': [
        'Social Environment Megastructure Planning',
        'Engineering Basic Design'
    ],
    'Required General': [
        'Writing',
        'College English',
        'Christianity and Modern Society',
        'RC101',
        'Social Participation'
    ],
    'University General': [
        'University General (Literature and Arts)',
        'University General (Values and Ethics)',
        'University General (Nation and Society)',
        'University General (Region and World)',
        'University General (Language and Expression)'
    ],
    'Others': [
        'Integrated Design Basics',
        'Chapel'
    ]
}