# 필수 메서드 - 생성: __init__(), 정보: __str__()
class Bike:
    def __init__(self, color, gears):
        self.color = color
        self.gears = gears

    def __str__(self):
        return f"{self.color} 자전거(기어{self.gears})"

# 자전거 객체 생성
bike1 = Bike("노랑", 5);
print(bike1) #노랑 자전거(기어5)

# 자전거 3대 생성 - 리스트 출력
print("***** 자전거 리스트 *****")
bikes = [
    Bike("파랑", 7), 
    Bike("검정", 21),
    Bike("흰색", 10),
]
for bike in bikes:
    print(bike)


