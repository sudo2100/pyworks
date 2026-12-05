# 연산자 - 대입, 산술, 비교 연산자
# 산술 연산자 
"""
a = 7
b = 2

print(a+b, a-b, a*b, a/b)
print(a // b) # 7 // 2 = 3(몫)
print(a % b) # 7 % 2 = 1(나머지)
print(a ** b) # 7**2 = 49
"""

# 복합대입연산자 (+=, -=)
# 현재 count에 1을 더하시오.
count = 10
count += 1  #count = count + 1
print("count =", count)

# 현재 count에 10을 곱하시오.
count *= 10 #count = count * 10
print("count =", count)

# 몫과 나머지 계산
"""
bread = 30
people = 4

print("한사람 몫 :", bread // people)
print("남은 빵:", bread % people)
"""
# 비교 연산자 - >, >=, <, <=, ==, !=
x = 3
y = -2
print(x > y)  # True
print(x < y)  # False
print(x == y) # False
print(x != y) # True

# 논리 연산자 - 비교 구문이 2개 이상일때
"""
and - 2개의 조건이 모두 참일 때 참 (True and True -> True)
or - 2개의 조건중 하나만 참이어도 참 (True or False -> True) 
not - 조건의 반대 (not True -> False)
"""
x = 3
y = -2

result = (x > y) and (y > 0) # True and False
print("결과1:", result) # False

result = (x > y) or (y > 0) # True and False
print("결과2:", result) # True

result = not (y > 0)
print("결과3:", result) # True

# 문자 더하기(연결 연산자)
str1 = "안녕"
str2 = "하세요"
print(str1 + str2)

# str(숫자형) - 숫자형을 문자형으로 변환하는 함수
fruit = "사과"
count = 4
print(fruit + "의 개수: " + str(count))