# 변수 - 데이터를 담는 이름표가 붙은 상자(메모리)
# 변수의 선언과 초기화
level = 5
id = "cloud"

print("레벨 :", level)
print("아이디 :", id)

level = 6
id = "sky"

print("아이디는 ", id, "이고, 등급은", level, "입니다.")

# 나의 프로필
name = "안세영"
age = 24
city = '수원'

print(name, "님은 ", age, "세이고, 사는 곳은", city, "입니다.")
print(f"{name} 님은 {age}세이고, 사는 곳은 {city}입니다.")

# 자료형 - data type : type() 함수
print(type('하늘')) # <class 'str'>
print(type(256))  # <class 'int'>
print(type(0.98)) # <class 'float'>


