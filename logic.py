import config as config


def calculate_gpa(courses_with_grades):
    """
    GPA 계산
    courses_with_grades: [{'course': name, 'credits': n, 'grade': 'A+'}, ...]
    """
    total_points = 0.0
    total_credits = 0.0
    
    for item in courses_with_grades:
        grade = item['grade']
        credits = item['credits']
        
        # P/NP 과목은 학점 계산에서 제외
        if grade in ['P', 'NP'] or config.GRADE_POINTS.get(grade) is None:
            continue
        
        grade_point = config.GRADE_POINTS[grade]
        total_points += grade_point * credits
        total_credits += credits
    
    if total_credits == 0:
        return 0.0
    
    return round(total_points / total_credits, 2)


def calculate_semester_gpa(semester_courses):
    """학기별 GPA 계산"""
    return calculate_gpa(semester_courses)


def calculate_cumulative_gpa(all_semesters):
    """전체 누적 GPA 계산"""
    all_courses = []
    for semester_courses in all_semesters.values():
        all_courses.extend(semester_courses)
    return calculate_gpa(all_courses)


def calculate_total_credits(courses_with_grades):
    """총 이수 학점 계산"""
    return sum(item['credits'] for item in courses_with_grades)


def recommend_retake_courses(courses_with_grades):
    """재수강 추천 과목 찾기 - B0 이하, 전공 필수 교양"""
    retake_candidates = []
    
    for item in courses_with_grades:
        grade = item['grade']
        course = item['course']
        credits = item['credits']
        
        # P/F 과목은 제외
        if grade in ['P', 'NP']:
            continue
        
        grade_point = config.GRADE_POINTS.get(grade, 0)
        
        # B0(3.0) 이하이거나 중요한 전공 과목
        is_low_grade = grade_point <= config.RETAKE_THRESHOLD
        is_important = any(key in course for key in ['Physics', 'Mathematics', 'Chemistry', 'Biology'])
        
        if is_low_grade or (is_important and grade_point < 3.5):
            retake_candidates.append({
                'course': course,
                'credits': credits,
                'current_grade': grade,
                'current_point': grade_point,
                'reason': 'Low grade (≤B0)' if is_low_grade else 'Important major course'
            })
    
    return retake_candidates


def simulate_retake(all_semesters, retake_plan):
    """
    재수강 시뮬레이션
    retake_plan: [{'course': name, 'new_grade': 'A0', 'semester': 'Semester 1'}, ...]
    """
    simulated_semesters = {}
    
    for sem_name, courses in all_semesters.items():
        simulated_semesters[sem_name] = []
        for item in courses:
            # 재수강 계획에 있는 과목인지 확인
            retake_item = next((r for r in retake_plan if r['course'] == item['course'] and r['semester'] == sem_name), None)
            
            if retake_item:
                # 재수강 성적으로 교체
                simulated_semesters[sem_name].append({
                    'course': item['course'],
                    'credits': item['credits'],
                    'grade': retake_item['new_grade']
                })
            else:
                simulated_semesters[sem_name].append(item.copy())
    
    return simulated_semesters


def calculate_required_next_gpa(current_gpa, current_credits, target_gpa, next_credits):
    """다음 학기에 필요한 최소 GPA 계산"""
    if next_credits == 0:
        return current_gpa
    
    required_points = target_gpa * (current_credits + next_credits) - current_gpa * current_credits
    required_gpa = required_points / next_credits
    
    return round(required_gpa, 2)


def check_major_foundation(courses_list):
    """전공기초 이수 여부 확인"""
    taken_courses = {item['course'] for item in courses_list}
    taken_foundation = taken_courses & config.MAJOR_FOUNDATION
    
    if taken_foundation:
        return True, f"[OK] Completed: {', '.join(taken_foundation)}"
    else:
        missing = ', '.join(config.MAJOR_FOUNDATION)
        return False, f"[WARNING] Major foundation not taken!\nRequired (choose 1): {missing}"


def check_bsm_status(courses_list):
    """BSM 이수 현황 확인"""
    taken_courses = {item['course'] for item in courses_list}
    
    math_courses = taken_courses & config.BSM_MATH
    science_courses = taken_courses & config.BSM_SCIENCE
    info_courses = taken_courses & config.BSM_INFO
    
    # 학점 계산
    math_credits = sum(item['credits'] for item in courses_list if item['course'] in config.BSM_MATH)
    science_credits = sum(item['credits'] for item in courses_list if item['course'] in config.BSM_SCIENCE)
    info_credits = sum(item['credits'] for item in courses_list if item['course'] in config.BSM_INFO)
    
    result = f"[Mathematics] {len(math_courses)} courses, {math_credits} credits (Recommended: {config.BSM_RECOMMENDED['Math']}+)\n"
    result += f"[Science] {len(science_courses)} courses, {science_credits} credits (Recommended: {config.BSM_RECOMMENDED['Science']}+)\n"
    result += f"[Information] {len(info_courses)} courses, {info_credits} credits (Recommended: {config.BSM_RECOMMENDED['Info']}+)\n"
    
    total_bsm = math_credits + science_credits + info_credits
    result += f"\n→ Total BSM: {total_bsm} credits"
    
    is_sufficient = (
        math_credits >= config.BSM_RECOMMENDED['Math'] and
        science_credits >= config.BSM_RECOMMENDED['Science'] and
        info_credits >= config.BSM_RECOMMENDED['Info']
    )
    
    return total_bsm, result, is_sufficient


def check_general_education(courses_list):
    """교양필수 이수 확인"""
    taken_courses = {item['course'] for item in courses_list}
    results = {}
    messages = []
    
    for category, options in config.REQUIRED_GENERAL.items():
        taken = [course for course in options if course in taken_courses]
        
        if taken:
            messages.append(f"[OK] {category}: {taken[0]}")
            results[category] = True
        else:
            messages.append(f"[NOT TAKEN] {category}: Not taken")
            results[category] = False
    
    return results, '\n'.join(messages)


def generate_future_courses_recommendation(taken_courses_list):
    """앞으로 들어야 할 과목 추천"""
    taken_set = {item['course'] for item in taken_courses_list}
    
    result = "\n[FUTURE COURSES TO TAKE]\n"
    result += "="*50 + "\n\n"
    
    for category, courses in config.FUTURE_COURSES.items():
        result += f"【{category}】\n"
        for course_name, credits in courses.items():
            if course_name == 'Note':
                result += f"  ※ {credits}\n"
            elif course_name not in taken_set:
                result += f"  ☐ {course_name} ({credits} credits)\n"
        result += "\n"
    
    # 2학년 필수 과목 강조
    result += "【SOPHOMORE YEAR - CRITICAL!】\n"
    for semester, courses in config.SOPHOMORE_REQUIRED.items():
        result += f"{semester}:\n"
        for course_name, value in courses.items():
            if course_name == 'Note':
                result += f"  ※ {value}\n"
            else:
                result += f"  ★ {course_name} ({value} credits)\n"
        result += "\n"
    
    return result


def generate_comprehensive_report(student_name, student_id, all_semesters, target_gpa=None, target_major=None):
    """종합 진단 리포트 생성"""
    result = "="*70 + "\n"
    result += f"  COMPREHENSIVE ACADEMIC DIAGNOSIS FOR {student_name} ({student_id})\n"
    result += "="*70 + "\n\n"
    
    # 1. 학기별 GPA
    result += "【SEMESTER GPA】\n"
    for sem_name, courses in all_semesters.items():
        sem_gpa = calculate_semester_gpa(courses)
        sem_credits = calculate_total_credits(courses)
        result += f"{sem_name}: GPA {sem_gpa} / {sem_credits} credits\n"
    
    # 2. 누적 GPA
    all_courses = []
    for courses in all_semesters.values():
        all_courses.extend(courses)
    
    cumulative_gpa = calculate_cumulative_gpa(all_semesters)
    total_credits = calculate_total_credits(all_courses)
    result += f"\nCumulative GPA: {cumulative_gpa} / {total_credits} credits\n"
    result += "-"*70 + "\n\n"
    
    # 3. 목표 학점 달성 분석
    if target_gpa:
        result += "【TARGET GPA ANALYSIS】\n"
        result += f"Target GPA: {target_gpa}\n"
        result += f"Current GPA: {cumulative_gpa}\n"
        
        if cumulative_gpa >= target_gpa:
            result += f"✓ Target achieved! (+{round(cumulative_gpa - target_gpa, 2)})\n"
        else:
            gap = round(target_gpa - cumulative_gpa, 2)
            result += f"✗ Gap: -{gap}\n\n"
            
            # 다음 학기 필요 학점 (15학점 가정)
            next_credits = 15
            required_gpa = calculate_required_next_gpa(cumulative_gpa, total_credits, target_gpa, next_credits)
            result += f"To achieve target GPA:\n"
            result += f"  Next semester ({next_credits} credits): GPA ≥ {required_gpa} required\n"
            
            if required_gpa > 4.5:
                result += f"  ⚠ Target GPA is difficult to achieve in one semester\n"
                result += f"  → Consider retaking low-grade courses\n"
        
        result += "-"*70 + "\n\n"
    
    # 4. 재수강 추천
    retake_candidates = recommend_retake_courses(all_courses)
    if retake_candidates:
        result += "【RETAKE RECOMMENDATIONS】\n"
        result += f"Found {len(retake_candidates)} course(s) for potential retake:\n\n"
        
        for i, candidate in enumerate(retake_candidates, 1):
            result += f"{i}. {candidate['course']}\n"
            result += f"   Current: {candidate['current_grade']} ({candidate['current_point']}) / {candidate['credits']} credits\n"
            result += f"   Reason: {candidate['reason']}\n\n"
        
        # 재수강 시뮬레이션 예시
        result += "Retake Simulation Examples:\n"
        
        # Case 1: 첫 번째 과목만 A0로
        if len(retake_candidates) >= 1:
            retake_plan = [{
                'course': retake_candidates[0]['course'],
                'new_grade': 'A0',
                'semester': next((sem for sem, courses in all_semesters.items() 
                                 if any(c['course'] == retake_candidates[0]['course'] for c in courses)), None)
            }]
            simulated = simulate_retake(all_semesters, retake_plan)
            new_gpa = calculate_cumulative_gpa(simulated)
            result += f"  Case 1: Retake '{retake_candidates[0]['course']}' → A0\n"
            result += f"          New GPA: {cumulative_gpa} → {new_gpa} (+{round(new_gpa - cumulative_gpa, 2)})\n\n"
        
        # Case 2: 첫 두 과목을 A0로
        if len(retake_candidates) >= 2:
            retake_plan = []
            for candidate in retake_candidates[:2]:
                semester = next((sem for sem, courses in all_semesters.items() 
                               if any(c['course'] == candidate['course'] for c in courses)), None)
                retake_plan.append({
                    'course': candidate['course'],
                    'new_grade': 'A0',
                    'semester': semester
                })
            simulated = simulate_retake(all_semesters, retake_plan)
            new_gpa = calculate_cumulative_gpa(simulated)
            result += f"  Case 2: Retake both courses → A0\n"
            result += f"          New GPA: {cumulative_gpa} → {new_gpa} (+{round(new_gpa - cumulative_gpa, 2)})\n"
        
        result += "-"*70 + "\n\n"
    
    # 5. 전공기초 확인
    result += "【MAJOR FOUNDATION】\n"
    major_ok, major_msg = check_major_foundation(all_courses)
    result += major_msg + "\n"
    result += "-"*70 + "\n\n"
    
    # 6. BSM 확인
    result += "【BSM (Basic Science & Mathematics)】\n"
    _, bsm_msg, bsm_ok = check_bsm_status(all_courses)
    result += bsm_msg + "\n"
    result += "-"*70 + "\n\n"
    
    # 7. 교양필수 확인
    result += "【REQUIRED GENERAL EDUCATION】\n"
    _, general_msg = check_general_education(all_courses)
    result += general_msg + "\n"
    result += "-"*70 + "\n\n"
    
    # 8. 앞으로 들어야 할 과목
    result += generate_future_courses_recommendation(all_courses)
    result += "-"*70 + "\n\n"
    
    # 9. 전과/복전 정보
    if target_major and target_major != "Major Track":
        result += f"【{target_major.upper()} - TRANSFER/DOUBLE MAJOR】\n"
        if target_major in config.TRANSFER_REQUIRED:
            major_courses = config.TRANSFER_REQUIRED[target_major]
            result += f"Required courses for {target_major}:\n\n"
            for course, credits in major_courses.items():
                if course == 'Note':
                    result += f"※ {credits}\n"
                else:
                    taken = any(item['course'] == course for item in all_courses)
                    status = "✓" if taken else "☐"
                    result += f"{status} {course} ({credits} credits)\n"
            result += "-"*70 + "\n\n"
    
    # 10. 종합 경고
    result += "【OVERALL WARNINGS】\n"
    warnings = []
    
    if not major_ok:
        warnings.append("*** CRITICAL: Major foundation course not taken!")
    if target_gpa and cumulative_gpa < target_gpa:
        warnings.append(f"[WARNING] Current GPA ({cumulative_gpa}) below target ({target_gpa})")
    if len(retake_candidates) > 0:
        warnings.append(f"[NOTICE] {len(retake_candidates)} course(s) recommended for retake")
    
    if warnings:
        result += '\n'.join(warnings)
    else:
        result += "[OK] All requirements on track!"
    
    result += "\n\n" + "="*70
    result += "\n※ For accurate graduation requirements, consult the department office."
    
    return result