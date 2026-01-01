"""
파이썬 기본 문법: 리스트 (List)
"""

# ===== 1. 리스트 생성 =====
# 빈 리스트
empty_list = []
empty_list2 = list()

# 요소가 있는 리스트
fruits = ["사과", "바나나", "오렌지"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "문자열", 3.14, True]  # 다양한 타입 혼합 가능

print(fruits)


# ===== 2. 리스트 인덱싱 =====
fruits = ["사과", "바나나", "오렌지"]

print(fruits[0])   # "사과" (첫 번째 요소, 인덱스 0부터 시작)
print(fruits[1])   # "바나나"
print(fruits[-1])  # "오렌지" (마지막 요소, 음수 인덱스)
print(fruits[-2])  # "바나나" (뒤에서 두 번째)


# ===== 3. 리스트 슬라이싱 =====
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(numbers[2:5])    # [2, 3, 4] (인덱스 2부터 4까지)
print(numbers[:3])     # [0, 1, 2] (처음부터 2까지)
print(numbers[3:])     # [3, 4, 5, 6, 7, 8, 9] (인덱스 3부터 끝까지)
print(numbers[:])      # 전체 복사
print(numbers[::2])    # [0, 2, 4, 6, 8] (2씩 건너뛰기)
print(numbers[::-1])   # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0] (역순)


# ===== 4. 리스트 요소 추가 =====
fruits = ["사과"]

# append(): 끝에 하나 추가
fruits.append("바나나")
print(fruits)  # ['사과', '바나나']

# extend(): 여러 요소 추가 (리스트 연결)
fruits.extend(["오렌지", "포도"])
print(fruits)  # ['사과', '바나나', '오렌지', '포도']

# insert(): 특정 위치에 추가
fruits.insert(1, "딸기")
print(fruits)  # ['사과', '딸기', '바나나', '오렌지', '포도']


# ===== 5. 리스트 요소 제거 =====
fruits = ["사과", "바나나", "오렌지", "바나나"]

# remove(): 값으로 제거 (첫 번째만)
fruits.remove("바나나")
print(fruits)  # ['사과', '오렌지', '바나나']

# pop(): 인덱스로 제거하고 반환
item = fruits.pop(0)
print(f"제거된 요소: {item}")  # '사과'
print(fruits)  # ['오렌지', '바나나']

# pop(): 인덱스 없으면 마지막 요소 제거
last = fruits.pop()
print(f"마지막 요소: {last}")  # '바나나'

# del: 인덱스로 제거
fruits = ["사과", "바나나", "오렌지"]
del fruits[1]
print(fruits)  # ['사과', '오렌지']


# ===== 6. 리스트 요소 수정 =====
fruits = ["사과", "바나나", "오렌지"]

fruits[1] = "딸기"
print(fruits)  # ['사과', '딸기', '오렌지']


# ===== 7. 리스트 검색 =====
fruits = ["사과", "바나나", "오렌지"]

# in 연산자: 포함 여부 확인
print("사과" in fruits)      # True
print("포도" in fruits)      # False

# index(): 요소의 인덱스 찾기
idx = fruits.index("바나나")
print(f"바나나의 인덱스: {idx}")  # 1

# count(): 요소 개수 세기
fruits = ["사과", "바나나", "사과", "오렌지"]
print(fruits.count("사과"))  # 2


# ===== 8. 리스트 정렬 =====
numbers = [3, 1, 4, 1, 5, 9, 2, 6]

# sort(): 원본 리스트 정렬 (변경)
numbers.sort()
print(numbers)  # [1, 1, 2, 3, 4, 5, 6, 9]

# 내림차순 정렬
numbers.sort(reverse=True)
print(numbers)  # [9, 6, 5, 4, 3, 2, 1, 1]

# sorted(): 새 리스트 반환 (원본 변경 안 함)
numbers = [3, 1, 4, 1, 5]
sorted_nums = sorted(numbers)
print(f"원본: {numbers}")        # [3, 1, 4, 1, 5]
print(f"정렬: {sorted_nums}")    # [1, 1, 3, 4, 5]

# reverse(): 역순으로 뒤집기
fruits = ["사과", "바나나", "오렌지"]
fruits.reverse()
print(fruits)  # ['오렌지', '바나나', '사과']


# ===== 9. 리스트 길이와 기본 함수 =====
fruits = ["사과", "바나나", "오렌지"]

print(len(fruits))      # 3 (길이)
print(max([1, 5, 3]))   # 5 (최대값)
print(min([1, 5, 3]))   # 1 (최소값)
print(sum([1, 2, 3]))   # 6 (합계)


# ===== 10. 리스트 복사 =====
# 얕은 복사 (shallow copy)
original = [1, 2, 3]
copy1 = original[:]        # 슬라이싱으로 복사
copy2 = list(original)     # list()로 복사
copy3 = original.copy()    # copy() 메서드

copy1[0] = 999
print(f"원본: {original}")  # [1, 2, 3] (변경 안 됨)
print(f"복사: {copy1}")     # [999, 2, 3]


# ===== 11. 리스트 컴프리헨션 =====
# 기존 방식
squares = []
for i in range(5):
    squares.append(i ** 2)
print(squares)  # [0, 1, 4, 9, 16]

# 리스트 컴프리헨션 (간결한 방식)
squares = [i ** 2 for i in range(5)]
print(squares)  # [0, 1, 4, 9, 16]

# 조건문 포함
even_squares = [i ** 2 for i in range(10) if i % 2 == 0]
print(even_squares)  # [0, 4, 16, 36, 64]


# ===== 12. 중첩 리스트 =====
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0])        # [1, 2, 3]
print(matrix[0][1])     # 2 (첫 번째 행, 두 번째 열)

# 중첩 리스트 순회
for row in matrix:
    for element in row:
        print(element, end=" ")
    print()  # 줄바꿈


# ===== 13. 리스트 연결과 반복 =====
list1 = [1, 2, 3]
list2 = [4, 5, 6]

# 연결
combined = list1 + list2
print(combined)  # [1, 2, 3, 4, 5, 6]

# 반복
repeated = [1, 2] * 3
print(repeated)  # [1, 2, 1, 2, 1, 2]


# ===== 14. 실전 예제 =====
# 학생 점수 평균 계산
scores = [85, 92, 78, 96, 88]
average = sum(scores) / len(scores)
print(f"평균 점수: {average}")

# 최고점과 최저점
print(f"최고점: {max(scores)}, 최저점: {min(scores)}")

