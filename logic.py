"""
Graduation Requirements Diagnosis Logic Module
Pure calculation functions separated from UI
"""

import config


def calculate_credits(courses):
    """
    Calculate total and category-specific credits from course list
    
    Returns:
        dict: {'total': total_credits, 'math': math_credits, 'science': science_credits, 'info': info_credits}
    """
    total = 0
    math = 0
    science = 0
    info = 0
    
    for course in courses:
        # Get credit for each course
        credit = config.COURSE_CREDITS.get(course, config.DEFAULT_CREDIT)
        total += credit
        
        # Aggregate BSM category credits
        if course in config.BSM_MATH:
            math += credit
        elif course in config.BSM_SCIENCE:
            science += credit
        elif course in config.BSM_INFO:
            info += credit
    
    return {
        'total': total,
        'math': math,
        'science': science,
        'info': info
    }


def check_major_foundation(courses):
    """Check if major foundation courses are completed"""
    taken = courses & config.MAJOR_FOUNDATION
    
    if taken:
        return True, f"[OK] Completed: {', '.join(taken)}"
    else:
        missing = ', '.join(config.MAJOR_FOUNDATION)
        return False, f"[WARNING] Major foundation course not taken!\nRequired (choose 1): {missing}"


def check_bsm(courses):
    """Analyze BSM (Basic Science & Mathematics) completion by credits"""
    credits = calculate_credits(courses)
    
    result = f"[Mathematics] {credits['math']} credits (Recommended: {config.BSM_RECOMMENDED['Math']}+ credits)\n"
    result += f"[Science] {credits['science']} credits (Recommended: {config.BSM_RECOMMENDED['Science']}+ credits)\n"
    result += f"[Information] {credits['info']} credits (Recommended: {config.BSM_RECOMMENDED['Info']}+ credits)\n"
    
    total_bsm = credits['math'] + credits['science'] + credits['info']
    result += f"\n→ Total BSM: {total_bsm} credits"
    
    # Check if recommended credits are met
    is_sufficient = (
        credits['math'] >= config.BSM_RECOMMENDED['Math'] and
        credits['science'] >= config.BSM_RECOMMENDED['Science'] and
        credits['info'] >= config.BSM_RECOMMENDED['Info']
    )
    
    return total_bsm, result, is_sufficient


def check_general_education(courses):
    """Check required general education courses"""
    results = {}
    messages = []
    
    for category, options in config.REQUIRED_GENERAL.items():
        taken = [course for course in options if course in courses]
        
        if taken:
            messages.append(f"[OK] {category}: {taken[0]}")
            results[category] = True
        else:
            messages.append(f"[NOT TAKEN] {category}: Not taken")
            results[category] = False
    
    return results, '\n'.join(messages)


def check_transfer_major(courses, target_major):
    """Check required courses for transfer/double major"""
    if target_major not in config.TRANSFER_REQUIRED:
        return None, f"No data for '{target_major}' major"
    
    required = set(config.TRANSFER_REQUIRED[target_major])
    taken = courses & required
    missing = required - taken
    
    result = f"Required courses: {len(required)}\n"
    result += f"Completed: {len(taken)}\n\n"
    
    if taken:
        result += f"[OK] Completed: {', '.join(taken)}\n"
    if missing:
        result += f"[NOT TAKEN] Not taken: {', '.join(missing)}"
    
    return len(taken), result


def get_sophomore_guide():
    """Generate sophomore year guide"""
    result = "[Sophomore Year Preview]\n\n"
    result += "Core courses for Civil & Environmental Engineering:\n"
    
    for course in config.SOPHOMORE_GUIDE['required']:
        result += f"  * {course}\n"
    
    result += "\nAdvanced Mathematics:\n"
    for course in config.SOPHOMORE_GUIDE['math_advanced']:
        result += f"  * {course}\n"
    
    result += "\nImportant Notes:\n"
    for tip in config.SOPHOMORE_GUIDE['tips']:
        result += f"  {tip}\n"
    
    return result


def generate_diagnosis(student_name, student_id, selected_courses, target_major=None):
    """
    Generate comprehensive diagnosis report
    
    Parameters:
        student_name: Student name
        student_id: Student ID
        selected_courses: List of selected courses
        target_major: Target major for transfer/double major (optional)
    
    Returns:
        Diagnosis result string
    """
    courses_set = set(selected_courses)
    
    # Build result text
    result = f"{'='*50}\n"
    result += f"  Graduation Requirements Diagnosis for {student_name} ({student_id})\n"
    result += f"{'='*50}\n\n"
    
    # 0. Credit Status
    credits = calculate_credits(selected_courses)
    result += "[Credit Status]\n"
    result += f"Total credits earned: {credits['total']} credits\n"
    result += f" - Mathematics: {credits['math']} credits\n"
    result += f" - Science: {credits['science']} credits\n"
    result += f" - Information: {credits['info']} credits\n\n"
    
    # 1. Major Foundation Diagnosis
    result += "[Major Foundation Courses]\n"
    major_ok, major_msg = check_major_foundation(courses_set)
    result += major_msg + "\n\n"
    
    # 2. BSM Diagnosis (credit-based)
    result += "[BSM (Basic Science & Mathematics)]\n"
    bsm_credits, bsm_msg, bsm_ok = check_bsm(courses_set)
    result += bsm_msg + "\n\n"
    
    # 3. General Education Diagnosis
    result += "[Required General Education]\n"
    general_results, general_msg = check_general_education(courses_set)
    result += general_msg + "\n\n"
    
    # 4. Transfer/Double Major Diagnosis (optional)
    if target_major and target_major != "Major Track":
        result += f"[{target_major} Transfer/Double Major]\n"
        _, transfer_msg = check_transfer_major(courses_set, target_major)
        result += transfer_msg + "\n\n"
    
    # 5. Overall Warnings
    result += "[Overall Warnings]\n"
    warnings = []
    
    if not major_ok:
        warnings.append("*** Major foundation course not taken (CRITICAL!)")
    if not bsm_ok:
        warnings.append(f"[WARNING] BSM recommended credits not met")
    if not all(general_results.values()):
        missing = [k for k, v in general_results.items() if not v]
        warnings.append(f"[WARNING] Required general education not taken: {', '.join(missing)}")
    
    if warnings:
        result += '\n'.join(warnings)
    else:
        result += "[OK] All requirements met!"
    
    result += "\n\n"
    
    # 6. Sophomore Year Guide
    result += get_sophomore_guide()
    
    result += "\n" + "="*50
    result += "\n※ For accurate graduation requirements, please consult the department office."
    
    return result