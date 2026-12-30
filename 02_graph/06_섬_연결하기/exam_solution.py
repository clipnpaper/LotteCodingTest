# =====================================================================
#  [PGS 42861] 섬 연결하기 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/42861
# =====================================================================

def solution(n, costs):
    parent = list(range(n))  # 처음에는 각자가 자기 집합의 대표

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # 경로 압축
            x = parent[x]
        return x

    total = 0
    # 싼 다리부터 검토 (크루스칼)
    for a, b, cost in sorted(costs, key=lambda e: e[2]):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra
            total += cost
    return total
