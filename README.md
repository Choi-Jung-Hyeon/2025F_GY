# 연세대학교 건설환경공학과 종합 학업 진단 시스템

## 프로젝트 소개
건설환경공학과 학생의 성적, GPA, 재수강 시뮬레이션, 졸업 요건을 종합적으로 진단하는 학업 관리 시스템입니다.

## 실행 방법

### 필요 환경
- Python 3.6 이상
- tkinter (Python 기본 포함)
- Pillow (선택 사항 - 로고 표시용)

### 실행 명령어
```bash
# 기본 실행
python main.py

# Pillow 설치 (로고 표시)
pip install pillow
python main.py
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

**구조:**
```python
class CourseInputDialog:
    def __init__(self, parent, course_data=None)
    def create_widgets(self, course_data)
    def ok_clicked(self)
```

**기능:**
- 과목명, 학점, 성적 입력
- Combobox로 과목 선택 (config.COMMON_COURSES에서 로드)
- Spinbox로 학점 입력 (0.5 ~ 4.0)
- Combobox로 성적 선택 (config.GRADE_LIST)
- OK/Cancel 버튼으로 확인/취소

**데이터 흐름:**
1. 사용자 입력 → `ok_clicked()`
2. 검증 (과목명 필수, 학점 유효성)
3. `self.result`에 저장: `{'course': name, 'credits': n, 'grade': grade}`
4. 다이얼로그 닫기

---

##### GraduationDiagnosisApp
메인 애플리케이션 클래스

**구조:**
```python
class GraduationDiagnosisApp:
    def __init__(self, root)
    def setup_styles(self)
    def create_widgets(self)
    def refresh_semester_display(self, semester_name)
    def add_course(self, semester_name)
    def edit_course(self, semester_name)
    def delete_course(self, semester_name)
    def load_sample_data(self)
    def clear_all_data(self)
    def save_data(self)
    def auto_load_data(self)
    def run_diagnosis(self)
```

**주요 속성:**
- `semesters_data`: 학기별 과목 데이터 딕셔너리
  ```python
  {
      'Semester 1': [{'course': '...', 'credits': 3, 'grade': 'A+'}, ...],
      'Semester 2': [...]
  }
  ```
- `semester_listboxes`: 학기별 Listbox 위젯 딕셔너리
- `save_file`: 저장 파일명 (`academic_data.json`)

**주요 메서드:**

1. **setup_styles()**
   - ttk 위젯 스타일 설정
   - 폰트, 색상, 테마 구성

2. **create_widgets()**
   - GUI 구성 요소 생성
   - 6개 섹션으로 구성:
     1. 기본 정보 입력 (이름, 학번, 목표 GPA)
     2. 학기별 과목 입력 (Notebook + Listbox)
     3. 진로 선택 (Radiobutton)
     4. 빠른 작업 버튼 (Load Sample, Clear, Save)
     5. 진단 버튼
     6. 결과 표시 (ScrolledText)

3. **refresh_semester_display(semester_name)**
   - Listbox 업데이트
   - 형식: `"과목명 (45자) | 학점 | 성적"`

4. **add_course(semester_name)**
   - CourseInputDialog 생성
   - 결과를 `semesters_data`에 추가
   - Listbox 새로고침

5. **edit_course(semester_name)**
   - 선택된 과목 수정
   - 기존 데이터로 CourseInputDialog 초기화
   - 결과로 데이터 업데이트

6. **delete_course(semester_name)**
   - 선택된 과목 삭제
   - 확인 다이얼로그 표시

7. **save_data() / auto_load_data()**
   - JSON 형식으로 저장/로드
   - 프로그램 시작 시 자동 로드

8. **run_diagnosis()**
   - `logic.generate_comprehensive_report()` 호출
   - 결과를 ScrolledText에 표시
   - 전공기초 미이수 시 경고 메시지 추가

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

## GUI 레이아웃

```
┌──────────────────────────────────────────────────┐
│ [Logo]                                           │
│ Yonsei University - Civil & Environmental Eng.   │
│ Diagnosis System with GPA Calculator             │
├──────────────────────────────────────────────────┤
│ 1. Basic Information & Target GPA                │
│    Name: [____] ID: [____] Target GPA: [3.8]     │
├──────────────────────────────────────────────────┤
│ 2. Semester Courses & Grades                     │
│ ┌────────────────────────────────────────────┐   │
│ │ [Semester 1] [Semester 2]                  │   │
│ ├────────────────────────────────────────────┤   │
│ │ Engineering Math(1)     │ 3.0 cr │ A+     │   │
│ │ Engineering Physics(1)  │ 4.0 cr │ B0     │   │
│ │                                            │   │
│ │ [Add] [Edit] [Delete]                      │   │
│ └────────────────────────────────────────────┘   │
├──────────────────────────────────────────────────┤
│ 3. Career Path                                   │
│    ◉ Major Track  ○ Urban Planning  ○ Other      │
├──────────────────────────────────────────────────┤
│ [Load Sample Data] [Clear All] [Save Data]       │
├──────────────────────────────────────────────────┤
│ [RUN COMPREHENSIVE DIAGNOSIS]                    │
├──────────────────────────────────────────────────┤
│ Diagnosis Results:                               │
│ ┌────────────────────────────────────────────┐   │
│ │ 【SEMESTER GPA】                          │   │
│ │ Semester 1: GPA 3.64 / 20.5 credits       │   │
│ │ Cumulative GPA: 3.59 / 38.0 credits       │   │
│ │ ...                                        │   │
│ └────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────┘
```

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
