# Civil and Environmental Engineering Graduation Requirements
# Data Module for Class of 2025

# Major Foundation Courses (Must take at least 1)
MAJOR_FOUNDATION = {
    'Social Environment Megastructure Planning',
    'Engineering Basic Design'
}

# BSM (Basic Science & Mathematics) Courses by Category
BSM_MATH = {
    'Engineering Mathematics(1)', 
    'Engineering Mathematics(2)',
    'Linear Algebra',
    'Differential Equations',
    'Probability and Statistics'
}

BSM_SCIENCE = {
    'General Physics(1)',
    'General Physics(2)', 
    'Physics Lab(1)',
    'Physics Lab(2)',
    'General Chemistry(1)',
    'General Chemistry(2)',
    'Chemistry Lab(1)',
    'Chemistry Lab(2)',
    'General Biology(1)',
    'General Biology(2)',
    'Biology Lab(1)',
    'Biology Lab(2)'
}

BSM_INFO = {
    'Engineering Information Processing',
    'Computer Programming',
    'Introduction to Data Science'
}

# Required General Education
REQUIRED_GENERAL = {
    'Writing': ['Writing', 'Advanced Writing'],
    'English': ['College English', 'Advanced English'],
    'Christianity': ['Christianity and Modern Society', 'Faith and Learning']
}

# Transfer/Double Major Required Courses
TRANSFER_REQUIRED = {
    'Urban Planning': ['Urban Planning Theory', 'Urban Design', 'Transportation Engineering'],
    'Architecture': ['Architectural Structure', 'Architectural Planning', 'Construction Management'],
    'Integrated Design': ['Integrated Design Basics', 'Design Studio', 'Design Thinking']
}

# Student Sample Data (Lee Gayoung)
STUDENT_DATA = {
    'name': 'Lee Gayoung',
    'student_id': '2025',
    'courses': {
        'Semester 1': [
            'Engineering Mathematics(1)',
            'General Physics(1)',
            'Physics Lab(1)',
            'College English',
            'Christianity and Modern Society',
            'Integrated Design Basics',
            'RC101'
        ],
        'Semester 2': [
            'Engineering Mathematics(2)',
            'General Biology(1)',
            'Engineering Information Processing',
            'Writing',
            'Linear Algebra'
        ]
    }
}

# Graduation Credit Requirements
GRADUATION_CREDITS = {
    'Major': 65,
    'General': 39,
    'Total': 130
}

# Course Credit Information
COURSE_CREDITS = {
    # Math Area
    'Engineering Mathematics(1)': 3,
    'Engineering Mathematics(2)': 3,
    'Linear Algebra': 3,
    'Differential Equations': 3,
    'Probability and Statistics': 3,
    
    # Science Area
    'General Physics(1)': 3,
    'General Physics(2)': 3,
    'Physics Lab(1)': 1,
    'Physics Lab(2)': 1,
    'General Chemistry(1)': 3,
    'General Chemistry(2)': 3,
    'Chemistry Lab(1)': 1,
    'Chemistry Lab(2)': 1,
    'General Biology(1)': 3,
    'General Biology(2)': 3,
    'Biology Lab(1)': 1,
    'Biology Lab(2)': 1,
    
    # Information Area
    'Engineering Information Processing': 3,
    'Computer Programming': 3,
    'Introduction to Data Science': 3,
    
    # Major Foundation
    'Social Environment Megastructure Planning': 3,
    'Engineering Basic Design': 3,
    
    # General Education
    'Writing': 3,
    'Advanced Writing': 3,
    'College English': 2,
    'Advanced English': 2,
    'Christianity and Modern Society': 3,
    'Faith and Learning': 3,
    
    # Others
    'RC101': 1,
    'Integrated Design Basics': 3,
    'Fashion Illustration': 3,
    'Understanding Modern Society': 3,
    'Introduction to Psychology': 3,
    'Chapel(A)': 0.5,
}

# Default credit for unlisted courses
DEFAULT_CREDIT = 3

# BSM Recommended Credits
BSM_RECOMMENDED = {
    'Math': 6,      # Freshman year recommended (Eng Math 1, 2)
    'Science': 6,   # Freshman year recommended (Choose 2 from Physics/Chemistry/Biology)
    'Info': 3       # Engineering Information Processing
}

# Sophomore Year Guide
SOPHOMORE_GUIDE = {
    'required': [
        'Engineering Understanding of Mechanics and Materials (Statics)',
        'Fluid Mechanics'
    ],
    'math_advanced': [
        'Numerical Analysis',
        'Computer Applications'
    ],
    'tips': [
        '[NOTE] Statics is REQUIRED in Sophomore Year Semester 1.',
        '[NOTE] Without Statics, you CANNOT take Materials Mechanics in Semester 2.',
        '[NOTE] Make Statics your TOP PRIORITY during course registration!'
    ]
}

# Course Categories for GUI Grouping
COURSE_CATEGORIES = {
    'Required Foundation': [
        'Christianity and Modern Society',
        'Faith and Learning',
        'Writing',
        'Advanced Writing',
        'College English',
        'Advanced English',
        'RC101'
    ],
    'BSM - Mathematics': [
        'Engineering Mathematics(1)',
        'Engineering Mathematics(2)',
        'Linear Algebra',
        'Differential Equations',
        'Probability and Statistics'
    ],
    'BSM - Science': [
        'General Physics(1)',
        'General Physics(2)',
        'Physics Lab(1)',
        'Physics Lab(2)',
        'General Chemistry(1)',
        'General Chemistry(2)',
        'Chemistry Lab(1)',
        'Chemistry Lab(2)',
        'General Biology(1)',
        'General Biology(2)',
        'Biology Lab(1)',
        'Biology Lab(2)'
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
    'Other Courses': [
        'Integrated Design Basics',
        'Fashion Illustration',
        'Understanding Modern Society',
        'Introduction to Psychology'
    ]
}