"""
파이썬 기본 문법: 클래스와 객체 (Class and Object)
"""

# ===== 1. 기본 클래스 정의 =====
class Person:
    """사람을 나타내는 클래스"""
    
    def __init__(self, name, age):
        """생성자 (초기화 메서드)"""
        self.name = name
        self.age = age
    
    def introduce(self):
        """자기소개 메서드"""
        print(f"안녕하세요, 저는 {self.name}이고 {self.age}세입니다")

# 객체 생성
person1 = Person("김철수", 30)
person1.introduce()  # 안녕하세요, 저는 김철수이고 30세입니다


# ===== 2. 클래스 변수와 인스턴스 변수 =====
class Dog:
    # 클래스 변수 (모든 인스턴스가 공유)
    species = "Canis familiaris"
    count = 0
    
    def __init__(self, name, age):
        # 인스턴스 변수 (각 인스턴스마다 독립적)
        self.name = name
        self.age = age
        Dog.count += 1  # 클래스 변수 접근
    
    def bark(self):
        print(f"{self.name}가 짖습니다: 멍멍!")

dog1 = Dog("바둑이", 3)
dog2 = Dog("멍멍이", 5)

print(f"총 개 수: {Dog.count}")  # 2
print(f"종: {dog1.species}")     # Canis familiaris


# ===== 3. 메서드 종류 =====
class Calculator:
    def __init__(self, value=0):
        self.value = value
    
    # 인스턴스 메서드 (일반 메서드)
    def add(self, num):
        self.value += num
        return self.value
    
    # 클래스 메서드
    @classmethod
    def from_string(cls, string):
        """문자열로부터 Calculator 생성"""
        return cls(int(string))
    
    # 정적 메서드 (인스턴스나 클래스에 접근 안 함)
    @staticmethod
    def multiply(a, b):
        return a * b

calc = Calculator(10)
calc.add(5)
print(calc.value)  # 15

calc2 = Calculator.from_string("20")
print(calc2.value)  # 20

result = Calculator.multiply(3, 4)
print(result)  # 12


# ===== 4. 접근 제어 (Public, Private) =====
class BankAccount:
    def __init__(self, balance):
        self.balance = balance          # Public (공개)
        self.__account_number = "12345"  # Private (비공개, __로 시작)
    
    def deposit(self, amount):
        self.balance += amount
    
    def get_account_number(self):
        return self.__account_number  # Private 접근은 메서드로

account = BankAccount(1000)
print(account.balance)              # 1000 (접근 가능)
# print(account.__account_number)   # 에러! 직접 접근 불가
print(account.get_account_number()) # 12345 (메서드로 접근)


# ===== 5. 상속 (Inheritance) =====
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        print(f"{self.name}가 소리를 냅니다")

class Dog(Animal):
    def speak(self):
        print(f"{self.name}가 짖습니다: 멍멍!")

class Cat(Animal):
    def speak(self):
        print(f"{self.name}가 울습니다: 야옹~")

dog = Dog("바둑이")
cat = Cat("야옹이")

dog.speak()  # 바둑이가 짖습니다: 멍멍!
cat.speak()  # 야옹이가 울습니다: 야옹~


# ===== 6. super() - 부모 클래스 호출 =====
class Parent:
    def __init__(self, name):
        self.name = name

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)  # 부모 클래스의 __init__ 호출
        self.age = age

child = Child("철수", 10)
print(f"{child.name}, {child.age}세")  # 철수, 10세


# ===== 7. 다중 상속 =====
class Flyable:
    def fly(self):
        print("날아갑니다")

class Swimmable:
    def swim(self):
        print("수영합니다")

class Duck(Flyable, Swimmable):
    pass

duck = Duck()
duck.fly()   # 날아갑니다
duck.swim()  # 수영합니다


# ===== 8. 특수 메서드 (Magic Methods) =====
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        """문자열로 변환할 때"""
        return f"Point({self.x}, {self.y})"
    
    def __repr__(self):
        """객체 표현"""
        return f"Point({self.x}, {self.y})"
    
    def __eq__(self, other):
        """== 연산자"""
        return self.x == other.x and self.y == other.y
    
    def __add__(self, other):
        """+ 연산자"""
        return Point(self.x + other.x, self.y + other.y)

p1 = Point(1, 2)
p2 = Point(3, 4)
p3 = Point(1, 2)

print(p1)          # Point(1, 2) (__str__ 호출)
print(p1 == p3)    # True (__eq__ 호출)
p4 = p1 + p2       # __add__ 호출
print(p4)          # Point(4, 6)


# ===== 9. 프로퍼티 (Property) =====
class Circle:
    def __init__(self, radius):
        self._radius = radius
    
    @property
    def radius(self):
        """읽기 전용 프로퍼티"""
        return self._radius
    
    @property
    def area(self):
        """계산된 프로퍼티"""
        return 3.14159 * self._radius ** 2

circle = Circle(5)
print(circle.radius)  # 5
print(circle.area)    # 78.53975


# ===== 10. 실전 예제: 학생 관리 시스템 =====
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []
    
    def add_grade(self, grade):
        self.grades.append(grade)
    
    def get_average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)
    
    def __str__(self):
        return f"학생: {self.name} (ID: {self.student_id}), 평균: {self.get_average():.2f}"

student = Student("김철수", "2024001")
student.add_grade(85)
student.add_grade(92)
student.add_grade(78)

print(student)  # 학생: 김철수 (ID: 2024001), 평균: 85.00


# ===== 11. 추상 클래스 (ABC) =====
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        """면적 계산 (하위 클래스에서 구현 필수)"""
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height

rect = Rectangle(5, 3)
print(f"사각형 면적: {rect.area()}")  # 15


# ===== 12. 데코레이터를 활용한 프로퍼티 =====
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    
    @property
    def celsius(self):
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("절대 영도보다 낮을 수 없습니다")
        self._celsius = value
    
    @property
    def fahrenheit(self):
        return self._celsius * 9/5 + 32

temp = Temperature(25)
print(f"섭씨: {temp.celsius}°C")        # 섭씨: 25°C
print(f"화씨: {temp.fahrenheit}°F")     # 화씨: 77.0°F
temp.celsius = 30  # setter 사용
print(f"섭씨: {temp.celsius}°C")        # 섭씨: 30°C

