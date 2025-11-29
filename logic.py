"""
졸업요건 진단 로직 모듈
UI와 분리된 순수 계산 함수들
"""

import config


def calculate_credits(courses):
    """
    수강 과목 리스트를 받아 총 학점 및 영역별 학점 계산
    
    Returns:
        dict: {'total': 총학점, 'math': 수학학점, 'science': 과학학점, 'info': 정보학점}
    """
    total = 0
    math = 0
    science = 0
    info = 0
    
    for course in courses:
        # 과목별 학점 가져오기
        credit = config.COURSE_CREDITS.get(course, config.DEFAULT_CREDIT)
        total += credit
        
        # BSM 영역별 학점 집계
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
    """전공기초 필수과목 이수 여부 확인"""
    taken = courses & config.MAJOR_FOUNDATION
    
    if taken:
        return True, f"✓ 이수 완료: {', '.join(taken)}"
    else:
        missing = ', '.join(config.MAJOR_FOUNDATION)
        return False, f"⚠️ [경고] 전공기초 과목 미이수!\n필수 과목 (둘 중 1개): {missing}"


def check_bsm(courses):
    """공학기초(BSM) 영역별 이수 현황 분석 - 학점 기반"""
    credits = calculate_credits(courses)
    
    result = f"[수학 영역] {credits['math']}학점 (권장 {config.BSM_RECOMMENDED['수학']}학점 이상)\n"
    result += f"[과학 영역] {credits['science']}학점 (권장 {config.BSM_RECOMMENDED['과학']}학점 이상)\n"
    result += f"[정보 영역] {credits['info']}학점 (권장 {config.BSM_RECOMMENDED['정보']}학점 이상)\n"
    
    total_bsm = credits['math'] + credits['science'] + credits['info']
    result += f"\n→ BSM 총 {total_bsm}학점 이수"
    
    # 권장 학점 충족 여부
    is_sufficient = (
        credits['math'] >= config.BSM_RECOMMENDED['수학'] and
        credits['science'] >= config.BSM_RECOMMENDED['과학'] and
        credits['info'] >= config.BSM_RECOMMENDED['정보']
    )
    
    return total_bsm, result, is_sufficient


def check_general_education(courses):
    """필수 교양 이수 여부 확인"""
    results = {}
    messages = []
    
    for category, options in config.REQUIRED_GENERAL.items():
        taken = [course for course in options if course in courses]
        
        if taken:
            messages.append(f"✓ {category}: {taken[0]}")
            results[category] = True
        else:
            messages.append(f"✗ {category}: 미이수")
            results[category] = False
    
    return results, '\n'.join(messages)


def check_transfer_major(courses, target_major):
    """전과/복전 필수과목 확인"""
    if target_major not in config.TRANSFER_REQUIRED:
        return None, f"'{target_major}' 전공 데이터 없음"
    
    required = set(config.TRANSFER_REQUIRED[target_major])
    taken = courses & required
    missing = required - taken
    
    result = f"필수 과목: {len(required)}개\n"
    result += f"이수 완료: {len(taken)}개\n\n"
    
    if taken:
        result += f"✓ 이수: {', '.join(taken)}\n"
    if missing:
        result += f"✗ 미이수: {', '.join(missing)}"
    
    return len(taken), result


def get_sophomore_guide():
    """2학년 진입 가이드 생성"""
    result = "🚀 【2학년 1학기 미리보기】\n\n"
    result += "건설환경공학 전공을 위한 핵심 과목:\n"
    
    for course in config.SOPHOMORE_GUIDE['required']:
        result += f"  📌 {course}\n"
    
    result += "\n수학 심화 과목:\n"
    for course in config.SOPHOMORE_GUIDE['math_advanced']:
        result += f"  📐 {course}\n"
    
    result += "\n주의사항:\n"
    for tip in config.SOPHOMORE_GUIDE['tips']:
        result += f"  {tip}\n"
    
    return result


def generate_diagnosis(student_name, student_id, selected_courses, target_major=None):
    """
    종합 진단 결과 생성
    
    Parameters:
        student_name: 학생 이름
        student_id: 학번
        selected_courses: 선택된 과목 리스트
        target_major: 전과/복전 희망 전공 (선택)
    
    Returns:
        진단 결과 문자열
    """
    courses_set = set(selected_courses)
    
    # 결과 텍스트 구성
    result = f"{'='*50}\n"
    result += f"  {student_name}({student_id})님의 졸업요건 진단 결과\n"
    result += f"{'='*50}\n\n"
    
    # 0. 학점 현황 (신규 추가)
    credits = calculate_credits(selected_courses)
    result += "【학점 현황】\n"
    result += f"총 이수 학점: {credits['total']}학점\n"
    result += f" - 수학: {credits['math']}학점\n"
    result += f" - 과학: {credits['science']}학점\n"
    result += f" - 정보: {credits['info']}학점\n\n"
    
    # 1. 전공기초 진단
    result += "【전공기초 필수과목】\n"
    major_ok, major_msg = check_major_foundation(courses_set)
    result += major_msg + "\n\n"
    
    # 2. BSM 진단 (학점 기반으로 업데이트)
    result += "【공학기초(BSM)】\n"
    bsm_credits, bsm_msg, bsm_ok = check_bsm(courses_set)
    result += bsm_msg + "\n\n"
    
    # 3. 필수교양 진단
    result += "【필수 교양】\n"
    general_results, general_msg = check_general_education(courses_set)
    result += general_msg + "\n\n"
    
    # 4. 전과/복전 진단 (선택사항)
    if target_major and target_major != "전공심화":
        result += f"【{target_major} 전과/복전】\n"
        _, transfer_msg = check_transfer_major(courses_set, target_major)
        result += transfer_msg + "\n\n"
    
    # 5. 종합 경고사항
    result += "【종합 경고】\n"
    warnings = []
    
    if not major_ok:
        warnings.append("🚨 전공기초 과목 미이수 (매우 중요!)")
    if not bsm_ok:
        warnings.append(f"⚠️ BSM 영역별 권장 학점 미달")
    if not all(general_results.values()):
        missing = [k for k, v in general_results.items() if not v]
        warnings.append(f"⚠️ 필수교양 미이수: {', '.join(missing)}")
    
    if warnings:
        result += '\n'.join(warnings)
    else:
        result += "✓ 모든 필수 요건 충족!"
    
    result += "\n\n"
    
    # 6. 2학년 진입 가이드 (신규 추가)
    result += get_sophomore_guide()
    
    result += "\n" + "="*50
    result += "\n※ 정확한 졸업요건은 학과 사무실에 문의하세요."
    
    return result