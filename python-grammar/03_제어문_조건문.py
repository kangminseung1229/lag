"""
파이썬 기본 문법: 조건문 (if, elif, else)
"""

# ===== 1. 기본 if 문 =====
age = 20

if age >= 18:
    print("성인입니다")
    print("투표 가능합니다")


# ===== 2. if-else 문 =====
temperature = 25

if temperature > 30:
    print("더워요!")
else:
    print("시원해요!")


# ===== 3. if-elif-else 문 =====
score = 85

if score >= 90:
    grade = "A"
    print(f"점수 {score}점, 등급: {grade}")
elif score >= 80:
    grade = "B"
    print(f"점수 {score}점, 등급: {grade}")
elif score >= 70:
    grade = "C"
    print(f"점수 {score}점, 등급: {grade}")
else:
    grade = "F"
    print(f"점수 {score}점, 등급: {grade}")


# ===== 4. 중첩 if 문 =====
age = 25
has_license = True

if age >= 18:
    if has_license:
        print("운전할 수 있습니다")
    else:
        print("면허가 필요합니다")
else:
    print("미성년자는 운전할 수 없습니다")


# ===== 5. 논리 연산자와 함께 사용 =====
age = 20
has_license = True

if age >= 18 and has_license:
    print("운전 가능")
else:
    print("운전 불가능")


# ===== 6. in 연산자 활용 =====
fruit = "사과"

if fruit in ["사과", "바나나", "오렌지"]:
    print(f"{fruit}는 과일입니다")
else:
    print(f"{fruit}는 과일이 아닙니다")


# ===== 7. 삼항 연산자 (간단한 조건문) =====
age = 20
status = "성인" if age >= 18 else "미성년자"
print(status)

# 위 코드는 아래와 동일:
# if age >= 18:
#     status = "성인"
# else:
#     status = "미성년자"


# ===== 8. 다중 조건 체크 =====
username = "admin"
password = "1234"

if username == "admin" and password == "1234":
    print("로그인 성공!")
elif username == "admin":
    print("비밀번호가 틀렸습니다")
elif password == "1234":
    print("사용자 이름이 틀렸습니다")
else:
    print("로그인 실패")


# ===== 9. None 체크 =====
value = None

if value is None:
    print("값이 없습니다")
else:
    print(f"값: {value}")


# ===== 10. truthy/falsy 값 =====
# Falsy 값: False, None, 0, "", [], {}, ()
# 나머지는 모두 Truthy

empty_list = []
if empty_list:
    print("리스트에 요소가 있습니다")
else:
    print("리스트가 비어있습니다")  # 이것이 출력됨

non_empty = [1, 2, 3]
if non_empty:
    print("리스트에 요소가 있습니다")  # 이것이 출력됨


# ===== 11. 복잡한 조건 예제 =====
year = 2024

# 윤년 판단
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year}년은 윤년입니다")
else:
    print(f"{year}년은 평년입니다")


# ===== 12. pass 키워드 =====
# 아무것도 하지 않지만 문법적으로 필요할 때 사용
age = 15

if age >= 18:
    pass  # 나중에 구현할 예정
else:
    print("미성년자입니다")

