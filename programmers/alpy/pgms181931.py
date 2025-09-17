# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/181931

# a= 첫째항(정수), d= 공차(정수), included= 길이 n인 boolean 배열
def solution(a, d, included):

    print(f"param: {a}, {d}, {included}")

    answer = 0
    depth = len(included)
    li = [0] * depth

    # 등차수열 배열 생성
    for n in range(depth):
        li[n] = a + (d * n)

    print(f"등차수열: {li}")

    # included <-> li 동일 인덱스에서 included True이면 li 원소를 answer에 더함
    for b in range(depth):
        if included[b]:
            answer += li[b]

    return answer


do = solution
print(do(3, 4, [True, False, False, True, True]))
print()
print(do(7, 1, [False, False, False, True, False, False, False]))
