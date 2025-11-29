"""
건설환경공학과 졸업요건 진단 프로그램
작성자: 이가영 (25학번)
목적: 1학년 종료 시점에서 졸업 및 전과/복전 요건 점검
"""

import config

def get_all_courses(student_courses):
    """학생이 수강한 모든 과목을 하나의 리스트로 통합"""
    all_courses = []
    for semester, courses in student_courses.items():
        all_courses.extend(courses)
    return all_courses


def check_major_foundation(courses):
    """전공기초 필수과목 이수 여부 확인 (가장 중요!)"""
    print("\n" + "="*60)
    print("【전공기초 필수과목 진단】")
    print("="*60)
    
    taken = courses & config.MAJOR_FOUNDATION  # 교집합 연산
    
    if taken:
        print(f"✓ 이수 완료: {', '.join(taken)}")
        return True
    else:
        print("⚠️  [경고] 전공기초 과목을 하나도 수강하지 않았습니다!")
        print(f"   필수 이수 과목 (둘 중 1개): {', '.join(config.MAJOR_FOUNDATION)}")
        print("   → 2학년 진급 전 반드시 이수해야 합니다.")
        return False


def check_bsm(courses):
    """공학기초(BSM) 영역별 이수 현황 분석"""
    print("\n" + "="*60)
    print("【공학기초(BSM) 이수 현황】")
    print("="*60)
    
    # 수학 영역
    math_taken = courses & config.BSM_MATH
    print(f"\n[수학 영역] 이수: {len(math_taken)}개")
    if math_taken:
        print(f"  이수 과목: {', '.join(math_taken)}")
    
    # 과학 영역
    science_taken = courses & config.BSM_SCIENCE
    print(f"\n[과학 영역] 이수: {len(science_taken)}개")
    if science_taken:
        print(f"  이수 과목: {', '.join(science_taken)}")
    
    # 정보 영역
    info_taken = courses & config.BSM_INFO
    print(f"\n[정보 영역] 이수: {len(info_taken)}개")
    if info_taken:
        print(f"  이수 과목: {', '.join(info_taken)}")
    
    total_bsm = len(math_taken) + len(science_taken) + len(info_taken)
    print(f"\n→ BSM 총 이수 과목 수: {total_bsm}개")
    
    return total_bsm


def check_general_education(courses):
    """필수 교양 이수 여부 확인"""
    print("\n" + "="*60)
    print("【필수 교양 이수 현황】")
    print("="*60)
    
    results = {}
    
    for category, options in config.REQUIRED_GENERAL.items():
        # 해당 카테고리의 과목 중 하나라도 수강했는지 확인
        taken = [course for course in options if course in courses]
        
        if taken:
            print(f"✓ {category}: {taken[0]} 이수 완료")
            results[category] = True
        else:
            print(f"✗ {category}: 미이수 (선택 가능: {', '.join(options)})")
            results[category] = False
    
    return results


def check_transfer_major(courses, target_major):
    """전과/복전 희망 시 필수 과목 확인"""
    if target_major not in config.TRANSFER_REQUIRED:
        print(f"\n※ '{target_major}' 전공 데이터가 없습니다.")
        return
    
    print("\n" + "="*60)
    print(f"【{target_major} 전과/복전 필수과목 확인】")
    print("="*60)
    
    required = set(config.TRANSFER_REQUIRED[target_major])
    taken = courses & required
    missing = required - taken
    
    print(f"필수 과목 수: {len(required)}개")
    print(f"이수 완료: {len(taken)}개")
    
    if taken:
        print(f"\n✓ 이수한 과목: {', '.join(taken)}")
    
    if missing:
        print(f"\n✗ 미이수 과목: {', '.join(missing)}")
        print("   → 전과/복전 전에 이수 권장")
    else:
        print("\n✓ 모든 필수 과목 이수 완료!")


def print_final_summary(major_ok, bsm_count, general_ok):
    """종합 진단 결과 요약"""
    print("\n" + "="*60)
    print("【종합 진단 결과】")
    print("="*60)
    
    warnings = []
    
    # 전공기초 체크
    if not major_ok:
        warnings.append("⚠️  전공기초 과목 미이수 (매우 중요!)")
    
    # BSM 권장 학점 체크 (예시: 최소 8개 권장)
    if bsm_count < 8:
        warnings.append(f"⚠️  BSM 과목 부족 (현재 {bsm_count}개, 권장 8개 이상)")
    
    # 필수교양 체크
    if not all(general_ok.values()):
        missing_gen = [k for k, v in general_ok.items() if not v]
        warnings.append(f"⚠️  필수교양 미이수: {', '.join(missing_gen)}")
    
    if warnings:
        print("\n[주의 사항]")
        for w in warnings:
            print(w)
    else:
        print("\n✓ 모든 필수 요건을 충족하고 있습니다!")
    
    print("\n※ 이 진단은 1학년 종료 시점 기준이며,")
    print("   정확한 졸업요건은 학과 사무실에 문의하세요.")


def main():
    """메인 실행 함수"""
    print("\n" + "="*60)
    print(" 건설환경공학과 졸업요건 진단 시스템")
    print("="*60)
    
    # 학생 정보 로드
    student = config.STUDENT_DATA
    print(f"\n학번: {student['student_id']}")
    print(f"이름: {student['name']}")
    
    # 수강 과목 통합
    all_courses = get_all_courses(student['courses'])
    courses_set = set(all_courses)  # 중복 제거 및 검색 효율화
    
    print(f"총 수강 과목 수: {len(all_courses)}개")
    
    # 각종 요건 체크
    major_ok = check_major_foundation(courses_set)
    bsm_count = check_bsm(courses_set)
    general_ok = check_general_education(courses_set)
    
    # 전과/복전 관심사 체크 (통합디자인 수강 이력 있음)
    if '통합디자인기초' in courses_set:
        check_transfer_major(courses_set, '통합디자인')
    
    # 종합 결과
    print_final_summary(major_ok, bsm_count, general_ok)
    
    print("\n" + "="*60)


if __name__ == "__main__":
    main()