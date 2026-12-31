# =====================================================================
#  [BOJ 1854] K번째 최단경로 찾기 - 정답 코드
#  난이도 : 백준 플래티넘 4
#  https://www.acmicpc.net/problem/1854
# =====================================================================

# [흐름도]
#   [준비] 정점마다 '최대 힙' best (크기 k), best[1]=[0]
#      ▼
#   ┌▶ (d, now) = 가장 짧은 경로 후보
#   │   이웃 nxt 마다 cost = d + c
#   │       ◇ best[nxt] 가 k 개 미만?  ─▶ 넣기
#   │       ◇ 아니면 cost < 현재 k번째? ─▶ 가장 긴 것과 교체
#   │       (넣었거나 교체했으면 힙에도 추가)
#   └──── 힙이 빌 때까지
#      ▼
#   [답] 각 정점의 k번째 길이 (k개 미만이면 -1)

# 우선순위 큐
import heapq


def solution(n, edges, k):
    # 인접 리스트
    graph = [[] for _ in range(n + 1)]
    # 도로 입력
    for a, b, c in edges:
        # 단방향
        graph[a].append((b, c))

    # best[x] : x 까지의 짧은 길이 k개. 부호를 뒤집어 저장해 맨 앞이 가장 긴 값
    best = [[] for _ in range(n + 1)]
    # 1번 도시까지의 첫 번째 경로 길이는 0
    best[1].append(0)
    # (길이, 도시)
    heap = [(0, 1)]

    # 확장할 경로가 남은 동안
    while heap:
        # 가장 짧은 경로부터 확장
        d, now = heapq.heappop(heap)
        # 다음 도로
        for nxt, c in graph[now]:
            # 새 경로의 길이
            cost = d + c
            # 아직 k개가 안 되면 무조건 보관
            if len(best[nxt]) < k:
                # 길이 기록
                heapq.heappush(best[nxt], -cost)
                # 이 경로를 더 뻗어 본다
                heapq.heappush(heap, (cost, nxt))
            # k개가 찼으면 가장 긴 것보다 짧을 때만
            elif cost < -best[nxt][0]:
                # 가장 긴 값을 빼고 새 값을 넣는다
                heapq.heapreplace(best[nxt], -cost)
                # 새 경로를 후보에 추가
                heapq.heappush(heap, (cost, nxt))

    # k개를 채운 도시만 맨 앞 값이 k번째 길이
    return [-h[0] if len(h) == k else -1 for h in best[1:]]
