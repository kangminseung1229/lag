"""
파이썬 기본 문법: 함수 (Function)
"""

# ===== 1. 기본 함수 정의와 호출 =====
def greet():
    """인사하는 함수 (docstring)"""
    print("안녕하세요!")

greet()  # 함수 호출


# ===== 2. 매개변수가 있는 함수 =====
def greet_name(name):
    print(f"안녕하세요, {name}님!")

greet_name("김철수")  # 안녕하세요, 김철수님!


# ===== 3. 반환값이 있는 함수 =====
def add(a, b):
    return a + b

result = add(3, 5)
print(result)  # 8


# ===== 4. 여러 매개변수 =====
def introduce(name, age, job):
    print(f"이름: {name}, 나이: {age}, 직업: {job}")

introduce("김철수", 30, "개발자")

# 키워드 인자 (순서 상관없음)
introduce(age=30, job="개발자", name="김철수")


# ===== 5. 기본값 매개변수 =====
def greet(name, greeting="안녕하세요"):
    print(f"{greeting}, {name}님!")

greet("김철수")              # 안녕하세요, 김철수님!
greet("김철수", "반갑습니다")  # 반갑습니다, 김철수님!


# ===== 6. 가변 인자 (*args) =====
def sum_numbers(*args):
    """여러 숫자의 합을 계산"""
    total = 0
    for num in args:
        total += num
    return total

print(sum_numbers(1, 2, 3))        # 6
print(sum_numbers(1, 2, 3, 4, 5))  # 15


# ===== 7. 키워드 가변 인자 (**kwargs) =====
def print_info(**kwargs):
    """키워드 인자들을 딕셔너리로 받음"""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="김철수", age=30, job="개발자")
# name: 김철수
# age: 30
# job: 개발자


# ===== 8. 여러 값 반환 (튜플 반환) =====
def get_name_age():
    return "김철수", 30

name, age = get_name_age()
print(f"{name}, {age}세")


# ===== 9. 람다 함수 (익명 함수) =====
# 일반 함수
def square(x):
    return x ** 2

# 람다 함수 (동일한 기능)
square_lambda = lambda x: x ** 2

print(square(5))          # 25
print(square_lambda(5))   # 25

# map(), filter()와 함께 사용
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x ** 2, numbers))
print(squares)  # [1, 4, 9, 16, 25]

evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4]


# ===== 10. 함수 내부에서 전역 변수 사용 =====
count = 0

def increment():
    global count  # 전역 변수 사용 선언
    count += 1

increment()
print(count)  # 1


# ===== 11. 지역 변수와 전역 변수 =====
x = "전역 변수"

def test():
    x = "지역 변수"  # 지역 변수가 새로 생성됨
    print(x)         # 지역 변수

test()
print(x)  # 전역 변수 (변경 안 됨)


# ===== 12. 내부 함수 (중첩 함수) =====
def outer():
    x = "외부"
    
    def inner():
        print(f"내부 함수: {x}")  # 외부 함수의 변수 접근 가능
    
    inner()

outer()


# ===== 13. 재귀 함수 =====
def factorial(n):
    """팩토리얼 계산 (재귀)"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120 (5! = 5 * 4 * 3 * 2 * 1)


# ===== 14. 타입 힌트 (Type Hints) =====
def add(a: int, b: int) -> int:
    """타입 힌트 추가 (선택사항)"""
    return a + b

result: int = add(3, 5)
print(result)


# ===== 15. 데코레이터 패턴 (간단 예제) =====
def my_decorator(func):
    def wrapper():
        print("함수 실행 전")
        func()
        print("함수 실행 후")
    return wrapper

@my_decorator
def say_hello():
    print("안녕하세요!")

say_hello()
# 함수 실행 전
# 안녕하세요!
# 함수 실행 후


# ===== 16. 실전 예제: 유틸리티 함수들 =====
# 리스트 평균 계산
def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

scores = [85, 92, 78, 96, 88]
print(f"평균: {average(scores)}")

# 문자열 검증
def is_valid_email(email):
    return "@" in email and "." in email.split("@")[1]

print(is_valid_email("user@example.com"))  # True
print(is_valid_email("invalid"))           # False

# 가장 긴 단어 찾기
def find_longest_word(words):
    return max(words, key=len)

words = ["파이썬", "프로그래밍", "언어"]
print(find_longest_word(words))  # 프로그래밍


# ===== 17. 함수 매개변수 순서 =====
# 올바른 순서:
# 1. 일반 매개변수
# 2. *args
# 3. 키워드 전용 매개변수 (기본값 있음)
# 4. **kwargs

def example(arg1, arg2, *args, keyword_arg="기본값", **kwargs):
    print(f"arg1: {arg1}, arg2: {arg2}")
    print(f"args: {args}")
    print(f"keyword_arg: {keyword_arg}")
    print(f"kwargs: {kwargs}")

example(1, 2, 3, 4, keyword_arg="값", extra="추가")
# arg1: 1, arg2: 2
# args: (3, 4)
# keyword_arg: 값
# kwargs: {'extra': '추가'}

