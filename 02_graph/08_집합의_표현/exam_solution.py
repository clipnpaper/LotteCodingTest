# =====================================================================
#  [BOJ 1717] 집합의 표현 - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/1717
# =====================================================================

def solution(n, ops):
    parent = list(range(n + 1))

    def find(x):
        # 대표를 찾을 때까지 올라가며 경로를 절반으로 줄인다
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    answer = []
    for t, a, b in ops:
        ra, rb = find(a), find(b)
        if t == 0:
            parent[ra] = rb
        else:
            answer.append("YES" if ra == rb else "NO")
    return answer
