# 리스트
my_list = [1, 2, 3, 4, 4, 5, 5]
print(my_list) #[1, 2, 3, 4, 4, 5, 5]
my_list[2] = 10
print(my_list[2]) #10

# 딕셔너리
my_dict = {"a": 1, "b": 2, "c": 3}
print(my_dict) #{'a': 1, 'b': 2, 'c': 3}
print(my_dict['c']) #3

# 튜플 - 리스트와 검색방법은 같지만 수정, 삭제 불가
my_tuple = (1, 2, 3, 4, 5)
print(my_tuple) #(1, 2, 3, 4, 5)
# my_tuple[2] = 10 #튜플은 수정 불가
print(my_tuple[2]) #3

# 집합 - 중복 제거, 순서 없음
my_set = {1, 2, 3, 4, 4, 5, 5}
print(my_set) #{1, 2, 3, 4, 5}
