"""
파이썬 기본 문법: 딕셔너리 (Dictionary)
키(Key)와 값(Value)의 쌍으로 이루어진 자료구조
"""

# ===== 1. 딕셔너리 생성 =====
# 빈 딕셔너리
empty_dict = {}
empty_dict2 = dict()

# 키-값 쌍으로 생성
person = {
    "이름": "김철수",
    "나이": 30,
    "직업": "개발자"
}

print(person)


# ===== 2. 딕셔너리 요소 접근 =====
person = {"이름": "김철수", "나이": 30}

# 키로 값 접근
print(person["이름"])  # "김철수"
print(person["나이"])  # 30

# get() 메서드 (키가 없어도 에러 안 남)
print(person.get("이름"))        # "김철수"
print(person.get("주소"))        # None (키가 없으면)
print(person.get("주소", "없음")) # "없음" (기본값 지정)


# ===== 3. 딕셔너리 요소 추가/수정 =====
person = {"이름": "김철수"}

# 추가
person["나이"] = 30
person["직업"] = "개발자"
print(person)  # {'이름': '김철수', '나이': 30, '직업': '개발자'}

# 수정 (같은 키에 다른 값 할당)
person["나이"] = 31
print(person)  # {'이름': '김철수', '나이': 31, '직업': '개발자'}

# update(): 여러 키-값 한 번에 추가/수정
person.update({"이메일": "kim@example.com", "나이": 32})
print(person)


# ===== 4. 딕셔너리 요소 제거 =====
person = {"이름": "김철수", "나이": 30, "직업": "개발자"}

# del 키워드
del person["직업"]
print(person)  # {'이름': '김철수', '나이': 30}

# pop(): 제거하고 값 반환
age = person.pop("나이")
print(f"제거된 나이: {age}")  # 30
print(person)  # {'이름': '김철수'}

# popitem(): 마지막 요소 제거하고 (키, 값) 튜플 반환
person = {"이름": "김철수", "나이": 30}
item = person.popitem()
print(f"제거된 항목: {item}")  # ('나이', 30)

# clear(): 모든 요소 제거
person.clear()
print(person)  # {}


# ===== 5. 딕셔너리 순회 =====
person = {"이름": "김철수", "나이": 30, "직업": "개발자"}

# 키만 순회
for key in person:
    print(key)

for key in person.keys():
    print(key)

# 값만 순회
for value in person.values():
    print(value)

# 키와 값 함께 순회 (가장 많이 사용)
for key, value in person.items():
    print(f"{key}: {value}")


# ===== 6. 딕셔너리 검색 =====
person = {"이름": "김철수", "나이": 30}

# in 연산자: 키 존재 여부 확인
print("이름" in person)      # True
print("주소" in person)      # False
print("김철수" in person.values())  # True (값 확인)


# ===== 7. 딕셔너리 메서드 =====
person = {"이름": "김철수", "나이": 30}

# keys(): 모든 키
print(list(person.keys()))   # ['이름', '나이']

# values(): 모든 값
print(list(person.values())) # ['김철수', 30]

# items(): 모든 (키, 값) 쌍
print(list(person.items()))  # [('이름', '김철수'), ('나이', 30)]

# copy(): 딕셔너리 복사
person_copy = person.copy()
print(person_copy)


# ===== 8. 중첩 딕셔너리 =====
students = {
    "학생1": {
        "이름": "김철수",
        "나이": 20,
        "점수": 85
    },
    "학생2": {
        "이름": "이영희",
        "나이": 21,
        "점수": 92
    }
}

print(students["학생1"]["이름"])  # "김철수"
print(students["학생2"]["점수"])  # 92


# ===== 9. 딕셔너리 컴프리헨션 =====
# 기존 방식
squares_dict = {}
for i in range(5):
    squares_dict[i] = i ** 2
print(squares_dict)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# 딕셔너리 컴프리헨션
squares_dict = {i: i ** 2 for i in range(5)}
print(squares_dict)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# 조건문 포함
even_squares = {i: i ** 2 for i in range(10) if i % 2 == 0}
print(even_squares)  # {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}


# ===== 10. 딕셔너리 병합 (Python 3.9+) =====
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

# | 연산자로 병합
merged = dict1 | dict2
print(merged)  # {'a': 1, 'b': 2, 'c': 3, 'd': 4}

# update() 메서드 (기존 방식)
dict1.update(dict2)
print(dict1)  # {'a': 1, 'b': 2, 'c': 3, 'd': 4}


# ===== 11. setdefault(): 키가 없으면 기본값 설정 =====
person = {"이름": "김철수"}

# 키가 없으면 추가
person.setdefault("나이", 0)
print(person)  # {'이름': '김철수', '나이': 0}

# 키가 있으면 기존 값 유지
person.setdefault("나이", 30)
print(person)  # {'이름': '김철수', '나이': 0} (변경 안 됨)


# ===== 12. 실전 예제: 학생 점수 관리 =====
scores = {
    "김철수": 85,
    "이영희": 92,
    "박민수": 78
}

# 평균 점수 계산
average = sum(scores.values()) / len(scores)
print(f"평균 점수: {average}")

# 최고점 학생 찾기
top_student = max(scores, key=scores.get)
print(f"최고점 학생: {top_student} ({scores[top_student]}점)")


# ===== 13. 실전 예제: 단어 빈도 세기 =====
text = "apple banana apple orange banana apple"
words = text.split()

word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1

print(word_count)  # {'apple': 3, 'banana': 2, 'orange': 1}

# collections.Counter 사용 (더 간단)
from collections import Counter
word_count = Counter(words)
print(word_count)  # Counter({'apple': 3, 'banana': 2, 'orange': 1})

