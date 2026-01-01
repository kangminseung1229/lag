"""
파이썬 기본 문법: 반복문 (for, while)
"""

# ===== 1. for 문 - 리스트 순회 =====
fruits = ["사과", "바나나", "오렌지"]

for fruit in fruits:
    print(fruit)


# ===== 2. for 문 - range 사용 =====
# range(n): 0부터 n-1까지
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# range(start, stop): start부터 stop-1까지
for i in range(1, 5):
    print(i)  # 1, 2, 3, 4

# range(start, stop, step): step만큼 증가
for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8


# ===== 3. for 문 - enumerate 사용 (인덱스와 값 함께) =====
fruits = ["사과", "바나나", "오렌지"]

for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
# 출력:
# 0: 사과
# 1: 바나나
# 2: 오렌지


# ===== 4. for 문 - 딕셔너리 순회 =====
person = {"이름": "김철수", "나이": 30, "직업": "개발자"}

# 키만 순회
for key in person:
    print(key)

# 키와 값 함께 순회
for key, value in person.items():
    print(f"{key}: {value}")


# ===== 5. for 문 - 문자열 순회 =====
text = "Python"

for char in text:
    print(char)
# P, y, t, h, o, n


# ===== 6. while 문 =====
count = 0

while count < 5:
    print(count)
    count += 1  # count = count + 1


# ===== 7. while 문 - 무한 루프 (주의!) =====
# while True:
#     print("무한 반복")
# 주석 처리한 이유: 실행하면 멈추지 않음!

# break로 무한 루프 탈출
count = 0
while True:
    if count >= 5:
        break  # 루프 종료
    print(count)
    count += 1


# ===== 8. continue - 다음 반복으로 건너뛰기 =====
for i in range(10):
    if i % 2 == 0:  # 짝수면
        continue    # 아래 코드 건너뛰고 다음 반복
    print(i)  # 홀수만 출력: 1, 3, 5, 7, 9


# ===== 9. break - 루프 즉시 종료 =====
for i in range(10):
    if i == 5:
        break  # 5가 되면 루프 종료
    print(i)  # 0, 1, 2, 3, 4만 출력


# ===== 10. 중첩 반복문 =====
# 구구단 출력 (2단만)
for i in range(1, 10):
    print(f"2 x {i} = {2 * i}")


# 전체 구구단
for i in range(2, 10):  # 2단부터 9단까지
    print(f"\n{i}단")
    for j in range(1, 10):  # 1부터 9까지
        print(f"{i} x {j} = {i * j}")


# ===== 11. else 절 (for/while와 함께) =====
# break 없이 루프가 정상 종료되면 else 실행
for i in range(5):
    print(i)
else:
    print("루프가 정상적으로 종료되었습니다")

# break로 종료되면 else 실행 안 됨
for i in range(5):
    if i == 3:
        break
    print(i)
else:
    print("이 메시지는 출력되지 않습니다")


# ===== 12. 리스트 컴프리헨션 (간단한 반복문 대체) =====
# 기존 방식
squares = []
for i in range(5):
    squares.append(i ** 2)
print(squares)  # [0, 1, 4, 9, 16]

# 리스트 컴프리헨션
squares = [i ** 2 for i in range(5)]
print(squares)  # [0, 1, 4, 9, 16]

# 조건문 포함
even_squares = [i ** 2 for i in range(10) if i % 2 == 0]
print(even_squares)  # [0, 4, 16, 36, 64]


# ===== 13. 실전 예제 - 리스트 합계 =====
numbers = [1, 2, 3, 4, 5]
total = 0

for num in numbers:
    total += num

print(f"합계: {total}")  # 15

# sum() 함수 사용 (더 간단)
print(f"합계: {sum(numbers)}")  # 15


# ===== 14. 실전 예제 - 최대값 찾기 =====
numbers = [3, 7, 2, 9, 1]
max_num = numbers[0]

for num in numbers:
    if num > max_num:
        max_num = num

print(f"최대값: {max_num}")  # 9

# max() 함수 사용 (더 간단)
print(f"최대값: {max(numbers)}")  # 9


# ===== 15. zip() - 여러 리스트 동시 순회 =====
names = ["김철수", "이영희", "박민수"]
ages = [25, 30, 35]

for name, age in zip(names, ages):
    print(f"{name}: {age}세")

