# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/181930

# a, b, c= 주사위(1~ 6) 정수
def solution(a, b, c):
    s1 = a + b + c
    s2 = (a ** 2) + (b ** 2) + (c ** 2)
    s3 = (a ** 3) + (b ** 3) + (c ** 3)

    kinds = len({a, b, c})

    if kinds == 1:
        return s1 * s2 * s3
    elif kinds == 2:
        return s1 * s2
    else:
        return s1


print(solution(2, 6, 1))
print(solution(5, 3, 3))
print(solution(4, 4, 4))
