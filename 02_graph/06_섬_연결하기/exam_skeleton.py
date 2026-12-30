# =====================================================================
#  [PGS 42861] 섬 연결하기 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42861
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 2 6 -s
# =====================================================================

def solution(n, costs):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    # TODO ① : 무엇을 기준으로 정렬?
    for a, b, cost in sorted(costs, key=__1__):
        ra, rb = find(a), find(b)
        # TODO ② : 사이클이 생기지 않는 조건
        if __2__:
            # TODO ③ : 두 집합 합치기
            __3__
            total += cost
    return total
