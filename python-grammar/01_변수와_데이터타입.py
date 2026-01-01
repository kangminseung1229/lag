"""
파이썬 기본 문법: 변수와 데이터 타입
"""

# ===== 1. 변수 선언 =====
# 파이썬은 타입을 명시하지 않아도 됩니다 (동적 타입)
name = "홍길동"
age = 25
height = 175.5
is_student = True

print(name, age, height, is_student)


# ===== 2. 숫자 타입 =====
# 정수 (int)
integer_num = 42
negative_num = -10
big_num = 1000000

# 실수 (float)
float_num = 3.14
scientific = 1.5e3  # 1500.0

# 복소수 (complex)
complex_num = 3 + 4j

print(f"정수: {integer_num}, 실수: {float_num}, 복소수: {complex_num}")


# ===== 3. 문자열 (str) =====
# 작은따옴표, 큰따옴표 모두 사용 가능
single_quote = '안녕하세요'
double_quote = "파이썬"
triple_quote = """여러 줄
문자열입니다"""

# f-string (포맷팅) - 파이썬 3.6+
name = "김철수"
age = 30
message = f"이름: {name}, 나이: {age}"
print(message)

# 문자열 연산
greeting = "안녕" + "하세요"  # 연결
repeat = "Python" * 3  # 반복
print(greeting)  # 안녕하세요
print(repeat)    # PythonPythonPython


# ===== 4. 불린 (bool) =====
is_true = True
is_false = False

# 비교 연산 결과는 불린
result = 10 > 5  # True
print(result)


# ===== 5. None 타입 =====
# 값이 없음을 나타냄
nothing = None
print(nothing)  # None


# ===== 6. 타입 확인 =====
print(type(name))      # <class 'str'>
print(type(age))       # <class 'int'>
print(type(height))    # <class 'float'>
print(type(is_student)) # <class 'bool'>


# ===== 7. 타입 변환 =====
num_str = "123"
num_int = int(num_str)      # 문자열 → 정수
num_float = float(num_str)  # 문자열 → 실수
str_num = str(123)          # 숫자 → 문자열

print(f"{num_int} (타입: {type(num_int)})")
print(f"{num_float} (타입: {type(num_float)})")
print(f"{str_num} (타입: {type(str_num)})")


# ===== 8. 여러 변수에 한 번에 할당 =====
a, b, c = 1, 2, 3
x = y = z = 0  # 모두 0으로 초기화

print(a, b, c)
print(x, y, z)


# ===== 9. 변수 이름 규칙 =====
# - 영문자, 숫자, 언더스코어(_) 사용
# - 숫자로 시작 불가
# - 예약어 사용 불가 (if, for, class 등)
# - 대소문자 구분

valid_name = "올바른 이름"
user_age = 25
_user_id = "123"
# 2invalid = "잘못된 이름"  # 에러!

