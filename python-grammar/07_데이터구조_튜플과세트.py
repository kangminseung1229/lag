"""
파이썬 기본 문법: 튜플(Tuple)과 세트(Set)
"""

# ============================================
# 튜플 (Tuple) - 변경 불가능한(immutable) 리스트
# ============================================

# ===== 1. 튜플 생성 =====
# 빈 튜플
empty_tuple = ()
empty_tuple2 = tuple()

# 요소가 있는 튜플
coordinates = (3, 5)
person = ("김철수", 30, "개발자")

# 괄호 없이도 생성 가능
coordinates = 3, 5
print(coordinates)  # (3, 5)

# 요소가 하나일 때는 쉼표 필수
single = (1,)  # 튜플
not_tuple = (1)  # 정수


# ===== 2. 튜플 인덱싱과 슬라이싱 =====
point = (10, 20, 30)

print(point[0])      # 10
print(point[-1])     # 30
print(point[1:3])    # (20, 30)


# ===== 3. 튜플 언패킹 (Unpacking) =====
coordinates = (3, 5)

# 각 변수에 값 할당
x, y = coordinates
print(f"x: {x}, y: {y}")  # x: 3, y: 5

# 여러 값 교환 (튜플 활용)
a, b = 10, 20
a, b = b, a  # 값 교환
print(f"a: {a}, b: {b}")  # a: 20, b: 10

# 함수에서 여러 값 반환
def get_name_age():
    return "김철수", 30

name, age = get_name_age()
print(f"{name}, {age}세")


# ===== 4. 튜플은 변경 불가능 =====
point = (1, 2, 3)

# point[0] = 10  # 에러! 튜플은 수정 불가

# 새로운 튜플 생성은 가능
new_point = point + (4,)
print(new_point)  # (1, 2, 3, 4)


# ===== 5. 튜플의 장점 =====
# - 딕셔너리 키로 사용 가능 (리스트는 불가)
# - 변하지 않는 값 저장에 적합
# - 메모리 효율적
# - 빠른 접근 속도


# ============================================
# 세트 (Set) - 중복 없는 요소들의 모음
# ============================================

# ===== 6. 세트 생성 =====
# 빈 세트
empty_set = set()  # {}는 딕셔너리로 인식됨

# 요소가 있는 세트
fruits = {"사과", "바나나", "오렌지"}
numbers = {1, 2, 3, 4, 5}

# 리스트에서 세트 생성 (중복 제거에 유용)
numbers_list = [1, 2, 2, 3, 3, 4]
unique_numbers = set(numbers_list)
print(unique_numbers)  # {1, 2, 3, 4} (중복 제거됨)


# ===== 7. 세트 요소 추가/제거 =====
fruits = {"사과", "바나나"}

# add(): 요소 하나 추가
fruits.add("오렌지")
print(fruits)  # {'사과', '바나나', '오렌지'}

# update(): 여러 요소 추가
fruits.update(["포도", "딸기"])
print(fruits)

# remove(): 요소 제거 (없으면 에러)
fruits.remove("바나나")
print(fruits)

# discard(): 요소 제거 (없어도 에러 안 남)
fruits.discard("포도")
fruits.discard("없는요소")  # 에러 안 남

# pop(): 임의의 요소 제거하고 반환
fruit = fruits.pop()
print(f"제거된 요소: {fruit}")


# ===== 8. 세트 연산 =====
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# 합집합 (Union)
union = set1 | set2
print(f"합집합: {union}")  # {1, 2, 3, 4, 5, 6}

union2 = set1.union(set2)
print(union2)

# 교집합 (Intersection)
intersection = set1 & set2
print(f"교집합: {intersection}")  # {3, 4}

intersection2 = set1.intersection(set2)
print(intersection2)

# 차집합 (Difference)
difference = set1 - set2
print(f"차집합: {difference}")  # {1, 2}

difference2 = set1.difference(set2)
print(difference2)

# 대칭차집합 (Symmetric Difference) - 둘 중 하나에만 있는 요소
sym_diff = set1 ^ set2
print(f"대칭차집합: {sym_diff}")  # {1, 2, 5, 6}

sym_diff2 = set1.symmetric_difference(set2)
print(sym_diff2)


# ===== 9. 세트 검색 =====
fruits = {"사과", "바나나", "오렌지"}

# in 연산자
print("사과" in fruits)    # True
print("포도" in fruits)    # False

# 부분집합 확인
set1 = {1, 2, 3}
set2 = {1, 2, 3, 4, 5}

print(set1.issubset(set2))      # True (set1이 set2의 부분집합)
print(set2.issuperset(set1))    # True (set2가 set1의 상위집합)
print(set1.isdisjoint({6, 7}))  # True (공통 요소 없음)


# ===== 10. 세트의 특징 =====
# - 순서 없음 (Python 3.7+ 부터는 삽입 순서 유지)
# - 중복 불가
# - 변경 가능 (mutable)
# - 빠른 검색 (해시 테이블 사용)

# 중복 제거 예제
numbers = [1, 2, 2, 3, 3, 4, 5, 5]
unique = list(set(numbers))
print(unique)  # [1, 2, 3, 4, 5] (순서는 보장 안 됨)


# ===== 11. 실전 예제 =====
# 두 리스트의 공통 요소 찾기
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

common = set(list1) & set(list2)
print(f"공통 요소: {common}")  # {4, 5}

# 두 리스트의 고유 요소 찾기
unique_to_list1 = set(list1) - set(list2)
unique_to_list2 = set(list2) - set(list1)
print(f"list1에만 있는 요소: {unique_to_list1}")  # {1, 2, 3}
print(f"list2에만 있는 요소: {unique_to_list2}")  # {8, 6, 7}


# ===== 12. frozenset (불변 세트) =====
# 세트는 딕셔너리 키로 사용 불가, frozenset은 가능

frozen = frozenset([1, 2, 3])
# frozen.add(4)  # 에러! 변경 불가

# 딕셔너리 키로 사용 가능
dict_with_frozen = {frozenset([1, 2]): "값"}
print(dict_with_frozen)

