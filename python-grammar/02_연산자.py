"""
파이썬 기본 문법: 연산자
"""

# ===== 1. 산술 연산자 =====
a, b = 10, 3

print(f"{a} + {b} = {a + b}")  # 13 (덧셈)
print(f"{a} - {b} = {a - b}")  # 7 (뺄셈)
print(f"{a} * {b} = {a * b}")  # 30 (곱셈)
print(f"{a} / {b} = {a / b}")  # 3.333... (나눗셈)
print(f"{a} // {b} = {a // b}")  # 3 (몫)
print(f"{a} % {b} = {a % b}")   # 1 (나머지)
print(f"{a} ** {b} = {a ** b}")  # 1000 (거듭제곱)


# ===== 2. 비교 연산자 =====
x, y = 5, 10

print(f"{x} == {y}: {x == y}")  # False (같음)
print(f"{x} != {y}: {x != y}")  # True (다름)
print(f"{x} < {y}: {x < y}")    # True (작음)
print(f"{x} > {y}: {x > y}")    # False (큼)
print(f"{x} <= {y}: {x <= y}")  # True (작거나 같음)
print(f"{x} >= {y}: {x >= y}")  # False (크거나 같음)


# ===== 3. 논리 연산자 =====
p, q = True, False

print(f"p and q: {p and q}")  # False (둘 다 True여야 True)
print(f"p or q: {p or q}")    # True (하나라도 True면 True)
print(f"not p: {not p}")      # False (반대)

# 실전 예제
age = 20
has_license = True

can_drive = age >= 18 and has_license
print(f"운전 가능: {can_drive}")


# ===== 4. 할당 연산자 =====
num = 10

num += 5   # num = num + 5 (15)
num -= 3   # num = num - 3 (12)
num *= 2   # num = num * 2 (24)
num /= 4   # num = num / 4 (6.0)
num //= 2  # num = num // 2 (3.0)
num %= 2   # num = num % 2 (1.0)
num **= 3  # num = num ** 3 (1.0)

print(f"최종 값: {num}")


# ===== 5. 멤버십 연산자 =====
# in: 포함되어 있는지 확인
# not in: 포함되어 있지 않은지 확인

fruits = ["사과", "바나나", "오렌지"]

print("사과" in fruits)        # True
print("포도" in fruits)        # False
print("포도" not in fruits)    # True

text = "Hello Python"
print("Python" in text)        # True


# ===== 6. 식별 연산자 =====
# is: 같은 객체인지 확인 (메모리 주소 비교)
# is not: 다른 객체인지 확인

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)   # True (값이 같음)
print(a is b)   # False (다른 객체)
print(a is c)   # True (같은 객체 참조)

# None 비교할 때는 == 대신 is 사용 권장
value = None
print(value is None)    # True
print(value == None)    # True (하지만 is 사용 권장)


# ===== 7. 비트 연산자 (고급) =====
# 실제로는 자주 사용하지 않지만 알아두면 유용

a, b = 5, 3  # 5 = 101(2진수), 3 = 011(2진수)

print(f"{a} & {b} = {a & b}")   # 1 (AND: 둘 다 1이면 1)
print(f"{a} | {b} = {a | b}")   # 7 (OR: 하나라도 1이면 1)
print(f"{a} ^ {b} = {a ^ b}")   # 6 (XOR: 다르면 1)
print(f"~{a} = {~a}")           # -6 (NOT: 비트 반전)
print(f"{a} << 1 = {a << 1}")   # 10 (왼쪽 시프트: 2배)
print(f"{a} >> 1 = {a >> 1}")   # 2 (오른쪽 시프트: 절반)


# ===== 8. 연산자 우선순위 =====
# 1. 괄호 ()
# 2. 거듭제곱 **
# 3. 곱셈, 나눗셈 *, /, //, %
# 4. 덧셈, 뺄셈 +, -
# 5. 비교 연산자 ==, !=, <, >, <=, >=
# 6. 논리 연산자 not, and, or

result = 2 + 3 * 4      # 14 (곱셈 먼저)
result2 = (2 + 3) * 4   # 20 (괄호 먼저)
print(f"2 + 3 * 4 = {result}")
print(f"(2 + 3) * 4 = {result2}")

