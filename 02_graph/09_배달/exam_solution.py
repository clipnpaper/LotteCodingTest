# =====================================================================
#  [PGS 12978] 배달 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/12978
# =====================================================================

# [흐름도]
#   [준비] 양방향 인접 리스트, dist[1]=0, 힙=[(0,1)]
#      ▼
#   [다익스트라] 가장 가까운 마을부터 확정하며 갱신
#      ▼
#   [답] dist <= K 인 마을 수

# 우선순위 큐
import heapq


def solution(N, road, K):
    # graph[x] : (이웃 마을, 시간) 목록
    graph = [[] for _ in range(N + 1)]
    # 도로 입력
    for a, b, c in road:
        # a → b
        graph[a].append((b, c))
        # b → a (양방향)
        graph[b].append((a, c))

    # 1번 마을에서의 최단 시간
    dist = [float("inf")] * (N + 1)
    # 출발 마을은 0
    dist[1] = 0
    # (시간, 마을)
    heap = [(0, 1)]

    # 후보가 있는 동안
    while heap:
        # 가장 빨리 도착하는 마을
        d, now = heapq.heappop(heap)
        # 낡은 정보면
        if d > dist[now]:
            # 건너뛴다
            continue
        # 연결된 도로
        for nxt, c in graph[now]:
            # 더 빠른 길이면
            if d + c < dist[nxt]:
                # 시간 갱신
                dist[nxt] = d + c
                # 후보에 추가
                heapq.heappush(heap, (dist[nxt], nxt))

    # K 시간 이하인 마을만 센다
    return sum(1 for d in dist[1:] if d <= K)
