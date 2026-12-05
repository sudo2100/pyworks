"""
** 함수(Function) 
 - 특정 작업을 수행하는 코드 블럭
 - 재사용하고 프로그램을 모듈화 한다.
 - 사용자 함수 : def로 만든 함수
"""
# 함수 정의
def greet(name):  # name-매개 변수 
    print(f"{name}님 안녕하세요~")

# 함수 호출
greet("황석영")

# return 값이 있는 함수
def add(x, y):
    return x + y

result = add(10, 20)
print("결과: ", result)

# 절대값 계산 함수
def my_abs(x):
    if x < 0:
        return -x #-(-5)
    else:
        return x

value = my_abs(-5)
value2 = my_abs(-20)
print(value, value2) #5, 20

# 두 수의 곱을 계산하는 함수(함수 이름: mul)
# 10과 20을 입력 받고(매개값 전달) 결과값 출력
def mul(x, y):
    return x * y

result = mul(10, 20)
print(result) #200
