# 연세대학교 건설환경공학과 종합 학업 진단 시스템

## 프로젝트 소개
건설환경공학과 학생의 성적, GPA, 재수강 시뮬레이션, 졸업 요건을 종합적으로 진단하는 학업 관리 시스템입니다.

## 주요 기능
- 학기별 과목 및 성적 관리
- GPA 자동 계산 (학기별/누적)
- 재수강 추천 및 시뮬레이션
- 졸업 요건 진단 (전공기초, BSM, 교양필수)
- 목표 GPA 달성을 위한 필요 학점 계산
- 전과/복수전공 요건 안내
- 데이터 자동 저장/로드

## 실행 방법

### 필요 환경
- Python 3.6 이상
- tkinter (Python 기본 포함)
- Pillow (선택 사항 - 로고 표시용)

### 실행 명령어
```bash
# 기본 실행
python3 main.py

# Pillow 설치 (로고 표시)
pip install pillow
python3 main.py
```

## 프로젝트 구조

```
2025F_GY/
├── main.py              # GUI 메인 프로그램
├── logic.py             # 비즈니스 로직 및 계산
├── config.py            # 설정 및 상수 데이터
├── yonsei_logo.png      # 로고 이미지 (선택)
└── academic_data.json   # 데이터 저장 파일 (자동 생성)
```

---

## 모듈별 상세 설명

### 1. config.py - 설정 및 데이터

#### 주요 상수
- `GRADE_POINTS`: 성적별 학점 (A+ = 4.3, A0 = 4.0, ..., F = 0.0)
- `GRADE_LIST`: 사용 가능한 성적 리스트
- `MAJOR_FOUNDATION`: 전공기초 과목 (2개 중 1개 필수)
- `BSM_MATH`, `BSM_SCIENCE`, `BSM_INFO`: 공학기초(BSM) 과목 분류
- `REQUIRED_GENERAL`: 교양필수 과목
- `FUTURE_COURSES`: 앞으로 들어야 할 과목
- `SOPHOMORE_REQUIRED`: 2학년 필수 과목
- `TRANSFER_REQUIRED`: 전과/복전별 필수과목
- `GRADUATION_CREDITS`: 졸업 학점 요건
- `COMMON_COURSES`: GUI에서 사용하는 과목 카테고리

#### 샘플 데이터
- `STUDENT_SAMPLE_DATA`: 테스트용 샘플 데이터 (2학기 분량)

---

### 2. logic.py - 비즈니스 로직

#### 핵심 함수

##### GPA 계산
```python
calculate_gpa(courses_with_grades)
```
- 입력: 과목 리스트 `[{'course': name, 'credits': n, 'grade': 'A+'}, ...]`
- 출력: GPA (4.5 만점 기준)
- 로직: `(grade_point × credits)의 합 / 총 학점`
- P/NP/S/U 성적은 계산에서 제외

##### 학기/누적 GPA
```python
calculate_semester_gpa(semester_courses)      # 학기별 GPA
calculate_cumulative_gpa(all_semesters)       # 전체 누적 GPA
```

##### 재수강 추천
```python
recommend_retake_courses(courses_with_grades)
```
- B0(3.0) 이하 과목 추출
- 중요 과목(Physics, Math, Chemistry, Biology) 중 3.5 미만 추출
- 반환: 재수강 후보 리스트 (과목명, 현재 성적, 이유 포함)

##### 재수강 시뮬레이션
```python
simulate_retake(all_semesters, retake_plan)
```
- 입력: 재수강 계획 `[{'course': name, 'new_grade': 'A0', 'semester': 'Semester 1'}, ...]`
- 로직: 기존 성적을 새 성적으로 교체 후 GPA 재계산
- 출력: 시뮬레이션된 학기 데이터

##### 목표 GPA 계산
```python
calculate_required_next_gpa(current_gpa, current_credits, target_gpa, next_credits)
```
- 목표 GPA 달성을 위해 다음 학기에 필요한 최소 GPA 계산
- 공식: `(목표GPA × 총학점 - 현재GPA × 현재학점) / 다음학기 학점`

##### 졸업 요건 확인
```python
check_major_foundation(courses_list)         # 전공기초 이수 확인
check_bsm_status(courses_list)               # BSM 이수 현황
check_general_education(courses_list)        # 교양필수 이수 확인
```

##### 과목 추천
```python
generate_future_courses_recommendation(taken_courses_list)
```
- 앞으로 들어야 할 과목 추천 (교양, 전공 등)

##### 종합 리포트 생성
```python
generate_comprehensive_report(student_name, student_id, all_semesters,
                              target_gpa=None, target_major=None)
```
- 모든 분석 결과를 종합한 리포트 생성
- 포함 내용: 학기별 GPA, 목표 학점 분석, 재수강 추천, 졸업 요건, 전과/복전 정보

---

### 3. main.py - GUI

#### 주요 클래스

##### CourseInputDialog
과목 추가/수정 다이얼로그 창

**기능:**
- 과목명, 학점, 성적 입력
- Combobox로 과목 선택 및 성적 선택
- Spinbox로 학점 입력 (0.5 ~ 4.0)

##### GraduationDiagnosisApp
메인 애플리케이션 클래스

**주요 특징:**
- Canvas 기반 전체 스크롤 지원 (마우스 휠 스크롤 가능)
- 최적화된 폰트 크기 (가독성 및 공간 효율성)
- 고정 크기 결과 창 (15줄)
- 자동 데이터 저장/로드

**주요 메서드:**

1. **create_widgets()**
   - Canvas와 Scrollbar를 사용한 스크롤 가능 UI
   - 6개 섹션 구성:
     1. 기본 정보 입력 (이름, 학번, 목표 GPA)
     2. 학기별 과목 입력 (Notebook + Listbox)
     3. 진로 선택 (전과/복전)
     4. 빠른 작업 버튼
     5. 진단 버튼
     6. 결과 표시 (ScrolledText, 15줄 고정)

2. **run_diagnosis()**
   - logic.generate_comprehensive_report() 호출
   - 전공기초 미이수 시 경고 메시지 추가
   - 결과를 ScrolledText에 표시

---

## 데이터 구조

### 과목 데이터
```python
{
    'course': 'Engineering Mathematics(1)',
    'credits': 3.0,
    'grade': 'A+'
}
```

### 학기 데이터
```python
{
    'Semester 1': [과목1, 과목2, ...],
    'Semester 2': [과목1, 과목2, ...]
}
```

### 저장 파일 (academic_data.json)
```json
{
    "name": "Student Name",
    "student_id": "2025123456",
    "target_gpa": 3.8,
    "career_path": "Major Track",
    "semesters": {
        "Semester 1": [...],
        "Semester 2": [...]
    }
}
```

---

## 주요 기능 흐름

### 1. 과목 추가
```
User clicks "Add"
→ CourseInputDialog 생성
→ 사용자 입력
→ OK 클릭
→ semesters_data에 추가
→ Listbox 새로고침
```

### 2. 진단 실행
```
User clicks "RUN DIAGNOSIS"
→ 입력 검증 (이름, 학번, 최소 1개 과목)
→ logic.generate_comprehensive_report() 호출
→ 결과 문자열 반환
→ ScrolledText에 표시
→ 전공기초 확인 후 경고 메시지 추가 (필요시)
```

### 3. 데이터 저장
```
User clicks "Save Data"
→ semesters_data + 기본정보 수집
→ JSON 직렬화
→ academic_data.json 저장
```

---

## UI 특징

- **전체 스크롤 지원**: Canvas 기반으로 마우스 휠 스크롤 가능
- **최적화된 폰트**: 가독성과 공간 효율성을 고려한 폰트 크기
- **고정 결과창**: Diagnosis Results는 15줄로 고정, 내부 스크롤바 제공
- **자동 저장/로드**: 프로그램 종료 시 자동 저장, 시작 시 자동 로드
- **섹션 구성**:
  1. 기본 정보 입력 (이름, 학번, 목표 GPA)
  2. 학기별 과목 관리 (Add/Edit/Delete)
  3. 진로 선택 (전과/복수전공)
  4. 작업 버튼 (샘플 로드, 전체 삭제, 저장)
  5. 진단 실행 버튼
  6. 결과 표시

---

## 기술 스택

- **언어**: Python 3.x
- **GUI 프레임워크**: tkinter
  - ttk (테마 위젯)
  - Notebook (탭)
  - Listbox (과목 목록)
  - ScrolledText (결과 표시)
  - Toplevel (다이얼로그)
- **데이터 저장**: JSON
- **이미지 처리**: Pillow (선택 사항)
- **아키텍처**: MVC 패턴
  - Model: config.py (데이터)
  - Controller: logic.py (로직)
  - View: main.py (GUI)

---

## 주요 알고리즘

### GPA 계산
```
total_points = Σ(grade_point_i × credits_i)  for all i where grade ∉ {P, NP, S, U}
total_credits = Σ(credits_i)                  for all i where grade ∉ {P, NP, S, U}
GPA = total_points / total_credits
```

### 목표 GPA 달성 필요 학점
```
required_points = target_gpa × (current_credits + next_credits) - current_gpa × current_credits
required_next_gpa = required_points / next_credits
```

### 재수강 시뮬레이션
```
1. 원본 학기 데이터 복사
2. 재수강 과목의 성적을 새 성적으로 교체
3. 전체 GPA 재계산
4. 변화량 계산 (new_gpa - current_gpa)
```

---

## 확장 가능성

- 학기 수 동적 추가/제거
- 더 많은 전공 지원
- 그래프/차트 시각화
- 과목별 상세 분석
- 학점 이수 현황 진행률 표시
- Excel/PDF 리포트 내보내기

---

**Last Updated**: 2025-12-12
