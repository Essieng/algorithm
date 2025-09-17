# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/181928

def solution(num_list):
    odds = ""
    even = ""
    for num in num_list:
        if num % 2 == 0:
            even += str(num)
        else:
            odds += str(num)

    return int(odds) + int(even)


print(solution([3, 4, 5, 2, 1]))
print(solution([5, 7, 8, 3]))
