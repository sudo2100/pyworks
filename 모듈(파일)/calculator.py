# calculator.py 모듈
# 덧셈 함수
def add(x, y):
    return x + y

# 뺄셈 함수
def sub(x, y):
    return x - y

# 곱셈 함수
def mul(x, y):
    return x * y

# 나눗셈 함수
def div(x, y):
    # 0으로 나누면 오류 대신 알기 쉬운 안내 문구를 반환합니다.
    if y == 0:
        return "오류: 0으로 나눌 수 없습니다."
    return x / y
