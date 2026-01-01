"""
파이썬 기본 문법: 예외 처리 (Exception Handling)
"""

# ===== 1. 기본 try-except =====
try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("0으로 나눌 수 없습니다!")


# ===== 2. 여러 예외 처리 =====
try:
    num = int(input("숫자를 입력하세요: "))
    result = 10 / num
    print(f"결과: {result}")
except ValueError:
    print("올바른 숫자를 입력하세요")
except ZeroDivisionError:
    print("0으로 나눌 수 없습니다")


# ===== 3. 모든 예외 잡기 (주의해서 사용) =====
try:
    # 어떤 코드든
    result = 10 / 0
except Exception as e:
    print(f"에러 발생: {e}")  # 에러 발생: division by zero


# ===== 4. else 절 =====
# 예외가 발생하지 않았을 때만 실행
try:
    num = int(input("숫자: "))
    result = 10 / num
except ValueError:
    print("숫자가 아닙니다")
except ZeroDivisionError:
    print("0으로 나눌 수 없습니다")
else:
    print(f"결과: {result}")  # 예외가 없을 때만 실행


# ===== 5. finally 절 =====
# 예외 발생 여부와 관계없이 항상 실행
try:
    file = open("test.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("파일을 찾을 수 없습니다")
finally:
    print("항상 실행됩니다")
    # 파일 닫기 등 정리 작업


# ===== 6. with 문 (권장 방식) =====
# 파일 등 리소스 관리에 유용
# 자동으로 파일을 닫아줌 (finally 불필요)

try:
    with open("test.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("파일을 찾을 수 없습니다")


# ===== 7. 예외 정보 출력 =====
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"에러 타입: {type(e).__name__}")
    print(f"에러 메시지: {e}")
    import traceback
    traceback.print_exc()  # 전체 에러 정보 출력


# ===== 8. 사용자 정의 예외 =====
class CustomError(Exception):
    """사용자 정의 예외"""
    pass

class NegativeNumberError(Exception):
    """음수 에러"""
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

def check_positive(num):
    if num < 0:
        raise NegativeNumberError("음수는 허용되지 않습니다")
    return num

try:
    check_positive(-5)
except NegativeNumberError as e:
    print(f"에러: {e}")


# ===== 9. raise로 예외 발생시키기 =====
def divide(a, b):
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다")
    return a / b

try:
    result = divide(10, 0)
except ValueError as e:
    print(f"에러: {e}")


# ===== 10. 예외 체이닝 =====
try:
    result = 10 / 0
except ZeroDivisionError:
    raise ValueError("계산 중 오류 발생") from None


# ===== 11. 자주 사용되는 내장 예외들 =====
# ValueError: 잘못된 값
try:
    int("abc")
except ValueError:
    print("변환할 수 없는 값")

# TypeError: 잘못된 타입
try:
    "문자열" + 123
except TypeError:
    print("타입이 맞지 않음")

# IndexError: 인덱스 범위 초과
try:
    items = [1, 2, 3]
    print(items[10])
except IndexError:
    print("인덱스가 범위를 벗어남")

# KeyError: 딕셔너리 키 없음
try:
    person = {"name": "김철수"}
    print(person["age"])
except KeyError:
    print("키가 없습니다")

# FileNotFoundError: 파일 없음
try:
    with open("없는파일.txt", "r") as f:
        pass
except FileNotFoundError:
    print("파일을 찾을 수 없습니다")

# AttributeError: 속성 없음
try:
    text = "hello"
    text.append("world")  # 문자열은 append 없음
except AttributeError:
    print("속성이 없습니다")


# ===== 12. 실전 예제: 안전한 입력 받기 =====
def get_number():
    """안전하게 숫자 입력 받기"""
    while True:
        try:
            num = float(input("숫자를 입력하세요: "))
            return num
        except ValueError:
            print("올바른 숫자를 입력하세요")

# number = get_number()
# print(f"입력한 숫자: {number}")


# ===== 13. 실전 예제: 파일 읽기 안전하게 =====
def read_file_safe(filename):
    """파일을 안전하게 읽기"""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "파일을 찾을 수 없습니다"
    except PermissionError:
        return "파일 읽기 권한이 없습니다"
    except Exception as e:
        return f"에러 발생: {e}"

content = read_file_safe("test.txt")
print(content)


# ===== 14. 예외 처리 모범 사례 =====
# 좋은 예: 구체적인 예외 처리
try:
    result = 10 / int(input("숫자: "))
except ValueError:
    print("숫자가 아닙니다")
except ZeroDivisionError:
    print("0으로 나눌 수 없습니다")

# 나쁜 예: 너무 포괄적인 예외 처리
# try:
#     result = 10 / int(input("숫자: "))
# except:  # 모든 예외를 잡음 (권장하지 않음)
#     print("에러 발생")


# ===== 15. 컨텍스트 매니저 (with 문 확장) =====
class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()
        return False  # 예외를 다시 발생시킴

# 사용
with FileManager("test.txt", "w") as f:
    f.write("안녕하세요")

