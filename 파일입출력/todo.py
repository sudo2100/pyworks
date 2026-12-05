# 할 일을 입력받아 todo.txt에 저장하는 프로그램입니다.

# 파일에 저장할 할 일을 모아 둡니다.
tasks = []

while True:
    task = input("오늘 할 일을 입력하세요 (끝내려면 빈 줄): ")

    # 빈 줄을 입력하면 더 이상 할 일을 받지 않습니다.
    if task == "":
        break

    tasks.append(task)

# 입력한 할 일을 파일 끝에 한 줄씩 덧붙입니다.
with open("todo.txt", "a", encoding="utf-8") as file:
    for task in tasks:
        file.write(task + "\n")

# 파일 전체를 읽어서 번호와 함께 보여 줍니다.
print("\n할 일 목록:")
with open("todo.txt", "r", encoding="utf-8") as file:
    for number, task in enumerate(file, start=1):
        print(f"{number}. {task.strip()}")
