"""
파이썬 기본 문법: 모듈과 패키지
"""

# ===== 1. 모듈 import =====
# 표준 라이브러리 모듈
import math
print(math.sqrt(16))  # 4.0
print(math.pi)        # 3.14159...

# 특정 함수만 import
from math import sqrt, pi
print(sqrt(16))  # 4.0
print(pi)        # 3.14159...

# 별칭(alias) 사용
import math as m
print(m.sqrt(16))

# 모든 함수 import (권장하지 않음)
# from math import *
# print(sqrt(16))


# ===== 2. 자주 사용하는 표준 라이브러리 =====
# datetime: 날짜/시간 처리
from datetime import datetime, timedelta
now = datetime.now()
print(f"현재 시간: {now}")

tomorrow = now + timedelta(days=1)
print(f"내일: {tomorrow}")

# random: 난수 생성
import random
print(random.randint(1, 10))      # 1~10 사이 랜덤 정수
print(random.choice(["가", "나", "다"]))  # 리스트에서 랜덤 선택

# os: 운영체제 관련
import os
print(os.getcwd())  # 현재 작업 디렉토리
# print(os.listdir("."))  # 현재 디렉토리 파일 목록

# sys: 시스템 관련
import sys
print(sys.version)  # 파이썬 버전

# json: JSON 처리
import json
data = {"name": "김철수", "age": 30}
json_str = json.dumps(data)  # 딕셔너리 → JSON 문자열
print(json_str)

data2 = json.loads(json_str)  # JSON 문자열 → 딕셔너리
print(data2)


# ===== 3. 커스텀 모듈 생성 =====
# utils.py 파일을 만들어서 아래 내용 저장했다고 가정
"""
# utils.py
def greet(name):
    return f"안녕하세요, {name}님!"

def add(a, b):
    return a + b
"""

# 다른 파일에서 사용
# import utils
# print(utils.greet("김철수"))
# print(utils.add(3, 5))

# from utils import greet
# print(greet("김철수"))


# ===== 4. 패키지 (Package) =====
# 패키지는 여러 모듈을 담는 디렉토리
# mypackage/
#   __init__.py  (패키지임을 나타내는 파일)
#   module1.py
#   module2.py

# 사용 예시:
# from mypackage import module1
# from mypackage.module2 import some_function


# ===== 5. __name__ == "__main__" =====
# 모듈이 직접 실행될 때와 import될 때를 구분

def main():
    print("메인 함수 실행")

if __name__ == "__main__":
    # 이 파일이 직접 실행될 때만 실행
    main()
    print("직접 실행됨")
else:
    # 다른 파일에서 import될 때
    print("import됨")


# ===== 6. dir() 함수로 모듈 내용 확인 =====
import math
print(dir(math))  # math 모듈의 모든 속성/함수 목록

# 특정 함수가 있는지 확인
print("sqrt" in dir(math))  # True


# ===== 7. help() 함수로 도움말 보기 =====
# help(math.sqrt)  # sqrt 함수의 도움말 출력


# ===== 8. 외부 패키지 설치 =====
# pip를 사용하여 외부 패키지 설치
# 터미널에서:
# pip install 패키지이름

# 예: pip install requests
# import requests
# response = requests.get("https://www.example.com")
# print(response.status_code)


# ===== 9. requirements.txt =====
# 프로젝트에 필요한 패키지 목록
# requirements.txt 파일에:
"""
requests==2.31.0
numpy==1.24.0
pandas==2.0.0
"""

# 설치: pip install -r requirements.txt


# ===== 10. 가상환경 (Virtual Environment) =====
# 프로젝트별로 독립적인 패키지 환경 생성

# 생성: python -m venv venv
# 활성화 (Mac/Linux): source venv/bin/activate
# 활성화 (Windows): venv\Scripts\activate
# 비활성화: deactivate


# ===== 11. 자주 사용하는 외부 패키지 예시 =====
# requests: HTTP 요청
# import requests
# response = requests.get("https://api.github.com")

# numpy: 수치 계산
# import numpy as np
# arr = np.array([1, 2, 3, 4, 5])

# pandas: 데이터 분석
# import pandas as pd
# df = pd.DataFrame({"이름": ["김철수", "이영희"], "나이": [30, 25]})

# matplotlib: 그래프 그리기
# import matplotlib.pyplot as plt
# plt.plot([1, 2, 3, 4])
# plt.show()


# ===== 12. 모듈 검색 경로 =====
import sys
print(sys.path)  # 모듈을 찾는 경로 목록


# ===== 13. __init__.py 파일 =====
# 패키지 초기화 파일
# 패키지가 import될 때 실행되는 코드

# __init__.py 예시:
# from .module1 import function1
# from .module2 import function2
# __all__ = ["function1", "function2"]


# ===== 14. 상대 import vs 절대 import =====
# 절대 import (권장)
# from mypackage.module1 import function1

# 상대 import
# from .module1 import function1  # 같은 패키지 내
# from ..parent_package.module import function  # 상위 패키지


# ===== 15. 실전 예제: 유틸리티 모듈 만들기 =====
# my_utils.py 파일 생성 예시
"""
def calculate_average(numbers):
    return sum(numbers) / len(numbers) if numbers else 0

def find_max(numbers):
    return max(numbers) if numbers else None

def is_even(num):
    return num % 2 == 0
"""

# 사용
# from my_utils import calculate_average, find_max
# numbers = [1, 2, 3, 4, 5]
# print(calculate_average(numbers))
# print(find_max(numbers))

