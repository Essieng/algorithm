# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/181929
from functools import reduce


# num_list= 정수가 담긴 리스트(각 원소: 1~ 9, 길이: 2~ 10)
def solution(num_list):
    if (sum(num_list) ** 2) > reduce(lambda x, y: x * y, num_list):
        return 1
    else:
        return 0


print(solution([3, 4, 5, 2, 1]))
print(solution([5, 7, 8, 3]))
