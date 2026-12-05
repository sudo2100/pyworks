
# 1부터 10까지 출력
for i in range(1, 11):
    print(i)

# 1부터 10까지의 합 출력
sum = 0
for i in range(1, 11):
    sum += i
print("sum =", sum)

# 1부터 10까지의 짝수의 합 계산
print("\n--- 1부터 10까지의 짝수의 합 ---")
even_sum = 0
for i in range(2, 11, 2):
    even_sum += i
    print(f"{i}", end=" ")
print(f"\n짝수의 합 = {even_sum}")

# if문
# 나이가 15세이상 이면 "관람가 등급"
age = 17
if age >= 15:
    print("관람가 등급")
print(f"나이는 {age}세 입니다.")
