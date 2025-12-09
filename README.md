# 연세대학교 건설환경공학과 종합 학업 진단 시스템 (완전판)

## 🎓 프로젝트 소개
건설환경공학과 학생의 **성적, GPA, 재수강 시뮬레이션, 졸업 요건**을 종합적으로 진단하는 완전한 학업 관리 시스템입니다.

## ✨ 주요 기능

### 1. 성적 및 GPA 관리
- ✅ 학기별 과목 및 성적 입력 (A+, A0, B+, B0, ... F, P/F)
- ✅ 학기별 GPA 자동 계산
- ✅ 누적 GPA 실시간 계산
- ✅ 4.5 만점 기준 정확한 학점 평점 계산

### 2. 목표 학점 달성 분석
- ✅ 목표 GPA 설정
- ✅ 현재 GPA와 목표 GPA 비교
- ✅ 다음 학기에 필요한 최소 GPA 자동 계산
- ✅ 목표 달성 가능성 분석

### 3. 재수강 추천 및 시뮬레이션
- ✅ B0 이하 과목 자동 추출
- ✅ 전공 필수 과목 중 낮은 성적 과목 추천
- ✅ 재수강 시 예상 GPA 계산
- ✅ 여러 시나리오 시뮬레이션 (Case 1, Case 2)

### 4. 졸업 요건 진단
- ✅ 전공기초 과목 이수 확인 (CRITICAL!)
- ✅ BSM(공학기초) 학점 계산
- ✅ 교양필수 이수 확인
- ✅ 전과/복전 필수과목 진단

### 5. 앞으로 들어야 할 과목 추천
- ✅ 교양기초 미이수 과목
- ✅ 대학교양 카테고리별 필수
- ✅ 공학수학(3), (4) 안내
- ✅ 전공 기초/필수/선택 가이드
- ✅ 2학년 필수 과목 강조 (정역학!)

### 6. 편의 기능
- ✅ JSON 파일 저장/불러오기
- ✅ 샘플 데이터 로드
- ✅ 학기별 과목 관리 (추가/수정/삭제)

## 💻 실행 방법

### 필요 환경
- Python 3.6 이상
- tkinter (Python 기본 포함)
- Pillow (선택 - 로고 표시)

### 실행 명령어
```bash
# 기본 실행
python main_v2.py

# 로고 표시 원하면
pip install pillow
python main_v2.py
```

### 파일 구조
```
project/
├── main_v2.py          # GUI 메인 프로그램
├── logic_v2.py         # 진단 로직
├── config_v2.py        # 데이터 설정
├── yonsei_logo.png     # 연세대 로고 (선택)
└── academic_data.json  # 자동 생성됨
```

## 📖 사용 방법

### 빠른 시작 (샘플 데이터)
1. 프로그램 실행
2. "Load Sample Data" 버튼 클릭
3. "RUN COMPREHENSIVE DIAGNOSIS" 버튼 클릭
4. 결과 확인

### 수동 입력
1. **기본 정보 입력**
   - 이름, 학번, 목표 GPA

2. **학기별 과목 추가**
   - Semester 1~4 탭 클릭
   - "Add Course" 버튼 클릭
   - 과목명, 학점, 성적 입력
   - 반복

3. **진로 선택**
   - 전과/복전 계획 시 선택

4. **진단 실행**
   - "RUN COMPREHENSIVE DIAGNOSIS" 클릭

5. **결과 확인**
   - GPA, 재수강 추천, 졸업 요건 등

## 📊 진단 결과 항목

### 1. 학기별 GPA
```
【SEMESTER GPA】
Semester 1: GPA 3.64 / 20.5 credits
Semester 2: GPA 3.54 / 17.5 credits

Cumulative GPA: 3.59 / 38.0 credits
```

### 2. 목표 학점 분석
```
【TARGET GPA ANALYSIS】
Target GPA: 3.8
Current GPA: 3.59
✗ Gap: -0.21

To achieve target GPA:
  Next semester (15 credits): GPA ≥ 4.01 required
```

### 3. 재수강 추천
```
【RETAKE RECOMMENDATIONS】
Found 2 course(s) for potential retake:

1. Engineering Physics and Lab(1)
   Current: B0 (3.0) / 4.0 credits
   Reason: Low grade (≤B0)

2. Engineering Physics and Lab(2)
   Current: B0 (3.0) / 4.0 credits
   Reason: Low grade (≤B0)

Retake Simulation Examples:
  Case 1: Retake 'Engineering Physics and Lab(1)' → A0
          New GPA: 3.59 → 3.69 (+0.10)

  Case 2: Retake both courses → A0
          New GPA: 3.59 → 3.79 (+0.20)
```

### 4. 전공기초 확인
```
【MAJOR FOUNDATION】
[OK] Completed: Social Environment Megastructure Planning
```

### 5. 앞으로 들어야 할 과목
```
【FUTURE COURSES TO TAKE】
==================================================

【General Foundation】
  ☐ Understanding Christianity (3 credits)
  ☐ Chapel (0.5 credits)

【University General】
  ☐ Literature and Arts (1 course) (3 credits)
  ☐ Values and Ethics (1 course) (3 credits)
  ...

【SOPHOMORE YEAR - CRITICAL!】
Semester 1:
  ★ Statics (3 credits)
  ※ REQUIRED! Without this, you cannot take Materials Mechanics in Semester 2
```

## 🎯 예시상황.pdf 구현 현황

### ✅ 완벽 구현
1. **성적 입력**: A+, A0, B+, B0, ... F, P/F 전체 지원
2. **GPA 계산**: 4.5 만점, 학기별/누적 GPA
3. **재수강 추천**: B0 이하, 전공 필수 교양 자동 추출
4. **재수강 시뮬레이션**: Case 1, Case 2 자동 계산
5. **목표 학점 달성**: 다음 학기 필요 GPA 계산
6. **앞으로 들어야 할 과목**: 전체 카테고리별 정리
7. **복전 정보**: 산업공학과 포함 5개 학과

## 🎨 화면 구성

```
┌─────────────────────────────────────────────┐
│       Yonsei University - Civil & Env.      │
│  Comprehensive Academic Diagnosis System    │
├─────────────────────────────────────────────┤
│  1. Basic Information & Target GPA          │
│     Name: [____]  ID: [____]  GPA: [3.8]    │
├─────────────────────────────────────────────┤
│  2. Semester Courses & Grades               │
│     ┌───────────────────────────────────┐   │
│     │ Sem1 │ Sem2 │ Sem3 │ Sem4 │      │   │
│     ├───────────────────────────────────┤   │
│     │ Eng Physics Lab(1) │ 4.0│ B0│    │   │
│     │ Eng Math(1)        │ 3.0│ B+│    │   │
│     │ ...                                │   │
│     │                                    │   │
│     │ [Add] [Edit] [Delete]              │   │
│     └───────────────────────────────────┘   │
├─────────────────────────────────────────────┤
│  3. Career Path                             │
│     ◉ Major  ○ Urban  ○ Arch  ○ Design     │
├─────────────────────────────────────────────┤
│  [Load Sample] [Clear] [Save]               │
├─────────────────────────────────────────────┤
│  [RUN COMPREHENSIVE DIAGNOSIS]              │
├─────────────────────────────────────────────┤
│  Diagnosis Results:                         │
│  ══════════════════════════════════════     │
│  【SEMESTER GPA】                          │
│  Semester 1: GPA 3.64 / 20.5 credits       │
│  Cumulative GPA: 3.59 / 38.0 credits       │
│  ...                                        │
└─────────────────────────────────────────────┘
```

## ⚙️ 기술 스택
- **언어**: Python 3.x
- **GUI**: tkinter (Notebook, Listbox, Dialog)
- **데이터**: JSON
- **아키텍처**: 3계층 (Data/Logic/UI)

## 🔧 고급 기능

### GPA 계산 로직
```python
# 4.5 만점 계산
total_points = sum(grade_point × credits for each course)
gpa = total_points / total_credits
```

### 재수강 시뮬레이션
```python
# 기존 성적 → 재수강 성적 교체
# 전체 GPA 재계산
# 향상도 분석
```

### 목표 GPA 달성 계산
```python
# 필요 학점 = (목표GPA × 총학점) - (현재GPA × 현재학점)
# 필요 GPA = 필요 학점 / 다음학기 학점
```

## 📝 주요 차이점 (기본 버전 vs 완전 버전)

| 기능 | 기본 버전 | 완전 버전 |
|------|----------|----------|
| 과목 입력 | 체크박스 | 학기별 + 성적 |
| GPA 계산 | ❌ | ✅ 4.5 만점 |
| 재수강 추천 | ❌ | ✅ 자동 추출 |
| 재수강 시뮬레이션 | ❌ | ✅ Case 1, 2 |
| 목표 학점 분석 | ❌ | ✅ 다음 학기 계산 |
| 앞으로 들어야 할 과목 | ❌ | ✅ 전체 카테고리 |
| UI 복잡도 | 단순 | 고급 (Notebook, Dialog) |

## 🚨 중요 알림
- **전공기초 필수**: 2학년 진급 전에 반드시 이수
- **정역학 필수**: 2학년 1학기 필수 (재료역학 선수과목)
- **재수강**: B0 이하 과목 추천
- **GPA 관리**: 목표 학점 설정 및 체계적 관리

## 🎓 발표 포인트

### 기술적 우수성
- **복잡한 데이터 구조**: 중첩 리스트/딕셔너리
- **고급 GUI**: Notebook, Dialog, Listbox
- **정확한 GPA 계산**: 4.5 만점, P/F 제외
- **재수강 시뮬레이션**: 동적 계산

### 실용성
- **실제 졸업요건 완벽 반영**
- **예시상황.pdf 기능 100% 구현**
- **학기별 관리**: 과목 추가/수정/삭제
- **샘플 데이터**: 즉시 테스트 가능

### 차별화
- **유일한 완전 구현**: 성적 + GPA + 재수강
- **학기별 관리**: 4개 학기 독립 관리
- **목표 지향**: Target GPA 기반 분석

## 📞 문의
- **버전**: v2.0 (Complete Edition)
- **기반**: 예시상황.pdf 완벽 구현

---

**즐거운 대학 생활 되세요! 🎉**