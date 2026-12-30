# =====================================================================
#  [BOJ 11657] 타임머신 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/11657
# =====================================================================

def solution(n, edges):
    INF = float("inf")
    dist = [INF] * (n + 1)
    dist[1] = 0

    for i in range(n):
        updated = False
        for a, b, c in edges:
            # 도달한 적 있는 도시에서만 뻗어 나간다
            if dist[a] != INF and dist[a] + c < dist[b]:
                dist[b] = dist[a] + c
                updated = True
                if i == n - 1:
                    return -1
        if not updated:  # 더 바뀔 것이 없으면 조기 종료
            break

    return [d if d != INF else -1 for d in dist[2:]]
