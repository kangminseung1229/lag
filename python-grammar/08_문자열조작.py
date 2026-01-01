"""
파이썬 기본 문법: 문자열 조작
"""

# ===== 1. 문자열 기본 =====
single = '작은따옴표'
double = "큰따옴표"
triple = """여러 줄
문자열입니다"""

# 이스케이프 문자
text = "안녕하세요\n파이썬입니다"  # \n: 줄바꿈
text2 = "이것은 \"인용\"입니다"     # \": 따옴표
text3 = "경로: C:\\Users\\Name"    # \\: 백슬래시

print(text)


# ===== 2. 문자열 포맷팅 =====
name = "김철수"
age = 30

# f-string (Python 3.6+, 가장 권장)
message = f"이름: {name}, 나이: {age}"
print(message)

# format() 메서드
message = "이름: {}, 나이: {}".format(name, age)
message2 = "이름: {0}, 나이: {1}, {0}님 안녕하세요".format(name, age)

# % 포맷팅 (구식, 잘 안 씀)
message = "이름: %s, 나이: %d" % (name, age)


# ===== 3. 문자열 연결 =====
# + 연산자
greeting = "안녕" + "하세요"
print(greeting)  # 안녕하세요

# join() 메서드 (리스트 요소 연결)
words = ["안녕", "하세요", "파이썬"]
sentence = " ".join(words)
print(sentence)  # 안녕 하세요 파이썬

# * 연산자 (반복)
repeat = "Python" * 3
print(repeat)  # PythonPythonPython


# ===== 4. 문자열 인덱싱과 슬라이싱 =====
text = "Python"

print(text[0])      # P (첫 번째 문자)
print(text[-1])     # n (마지막 문자)
print(text[1:4])    # yth (인덱스 1부터 3까지)
print(text[:3])     # Pyt (처음부터 2까지)
print(text[3:])     # hon (인덱스 3부터 끝까지)
print(text[::-1])   # nohtyP (역순)


# ===== 5. 문자열 검색 =====
text = "Hello Python World"

# find(): 위치 찾기 (없으면 -1)
print(text.find("Python"))    # 6
print(text.find("Java"))      # -1

# index(): 위치 찾기 (없으면 에러)
print(text.index("Python"))   # 6

# count(): 개수 세기
print(text.count("o"))        # 2

# in 연산자: 포함 여부
print("Python" in text)       # True
print("Java" in text)         # False

# startswith(), endswith(): 시작/끝 확인
print(text.startswith("Hello"))  # True
print(text.endswith("World"))    # True


# ===== 6. 문자열 변환 =====
text = "Hello Python"

# upper(), lower(): 대소문자 변환
print(text.upper())      # HELLO PYTHON
print(text.lower())      # hello python

# capitalize(), title(): 첫 글자 대문자
text2 = "hello world"
print(text2.capitalize())  # Hello world
print(text2.title())       # Hello World

# swapcase(): 대소문자 반전
print(text.swapcase())     # hELLO pYTHON


# ===== 7. 문자열 공백 제거 =====
text = "  Python  "

# strip(): 양쪽 공백 제거
print(f"'{text.strip()}'")      # 'Python'

# lstrip(), rstrip(): 왼쪽/오른쪽 공백 제거
print(f"'{text.lstrip()}'")     # 'Python  '
print(f"'{text.rstrip()}'")     # '  Python'


# ===== 8. 문자열 분리와 결합 =====
text = "사과,바나나,오렌지"

# split(): 문자열 분리
fruits = text.split(",")
print(fruits)  # ['사과', '바나나', '오렌지']

# splitlines(): 줄바꿈 기준 분리
multiline = "안녕\n하세요\n파이썬"
lines = multiline.splitlines()
print(lines)  # ['안녕', '하세요', '파이썬']

# join(): 리스트를 문자열로 결합
fruits = ["사과", "바나나", "오렌지"]
result = ", ".join(fruits)
print(result)  # 사과, 바나나, 오렌지


# ===== 9. 문자열 대체 =====
text = "Hello World"

# replace(): 문자열 대체
new_text = text.replace("World", "Python")
print(new_text)  # Hello Python

# 여러 개 동시 대체
text = "안녕하세요 안녕하세요"
new_text = text.replace("안녕", "Hello", 1)  # 첫 번째만
print(new_text)  # Hello하세요 안녕하세요


# ===== 10. 문자열 정렬 =====
text = "Python"

# center(), ljust(), rjust(): 공백으로 정렬
print(f"'{text.center(10)}'")    # '  Python  '
print(f"'{text.ljust(10)}'")     # 'Python    '
print(f"'{text.rjust(10)}'")     # '    Python'

# zfill(): 0으로 채우기
num = "42"
print(num.zfill(5))  # 00042


# ===== 11. 문자열 검증 메서드 =====
text1 = "Hello123"
text2 = "12345"
text3 = "HELLO"
text4 = "hello"
text5 = "   "

print(text1.isalnum())   # True (알파벳 또는 숫자)
print(text2.isdigit())   # True (숫자만)
print(text3.isupper())   # True (대문자만)
print(text4.islower())   # True (소문자만)
print(text5.isspace())   # True (공백만)
print(text1.isalpha())   # False (알파벳만, 숫자 포함해서)


# ===== 12. 문자열 길이와 기타 =====
text = "Python"

print(len(text))              # 6 (길이)
print(text * 3)               # PythonPythonPython (반복)
print("P" in text)            # True (포함 확인)


# ===== 13. 실전 예제: 문자열 처리 =====
# 이메일 주소에서 도메인 추출
email = "user@example.com"
domain = email.split("@")[1]
print(f"도메인: {domain}")  # example.com

# 파일명에서 확장자 분리
filename = "document.pdf"
name, extension = filename.rsplit(".", 1)
print(f"이름: {name}, 확장자: {extension}")

# 여러 줄 텍스트 처리
text = """
  첫 번째 줄
  두 번째 줄
  세 번째 줄
"""

# 각 줄의 공백 제거
lines = [line.strip() for line in text.strip().split("\n")]
print(lines)

# 문자열에서 숫자 추출
text = "가격: 10000원"
import re
numbers = re.findall(r'\d+', text)
print(numbers)  # ['10000']


# ===== 14. f-string 고급 사용법 =====
name = "김철수"
age = 30
height = 175.5

# 표현식 사용
print(f"내년 나이: {age + 1}")

# 포맷 지정
print(f"나이: {age:05d}")        # 나이: 00030 (5자리, 0으로 채움)
print(f"키: {height:.2f}")       # 키: 175.50 (소수점 2자리)
print(f"이름: {name:>10}")       # 이름:        김철수 (오른쪽 정렬)
print(f"이름: {name:<10}")       # 이름: 김철수        (왼쪽 정렬)

# 중괄호 출력
print(f"{{중괄호}}")             # {중괄호}

