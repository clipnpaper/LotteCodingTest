# =====================================================================
#  [BOJ 1916] 최소비용 구하기 - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/1916
# =====================================================================

# [흐름도]
#   [준비] 인접 리스트, dist[start]=0, 힙=[(0,start)]
#      ▼
#   ┌▶ (d, now) = 힙에서 가장 싼 항목
#   │   ◇ now == end ? ── 예 ──▶ [답] d
#   │   ◇ d > dist[now] ? ── 예 ─▶ 버림
#   │   이웃마다 더 싸면 dist 갱신 후 힙에 추가
#   └──── 반복

# 우선순위 큐
import heapq


def solution(n, buses, start, end):
    # graph[u] : (도착 도시, 비용) 목록
    graph = [[] for _ in range(n + 1)]
    # 버스 노선
    for u, v, cost in buses:
        # 단방향으로 등록
        graph[u].append((v, cost))

    # 출발 도시로부터의 최소 비용표
    dist = [float("inf")] * (n + 1)
    # 출발 비용 0
    dist[start] = 0
    # (비용, 도시)
    heap = [(0, start)]

    # 후보가 있는 동안
    while heap:
        # 가장 싼 도시를 꺼낸다
        d, now = heapq.heappop(heap)
        # 목적지가 꺼내졌다면
        if now == end:
            # 더 싼 길은 없으므로 즉시 종료
            return d
        # 이미 더 싼 값으로 처리된 항목
        if d > dist[now]:
            # 건너뛴다
            continue
        # 연결된 버스를 확인
        for nxt, cost in graph[now]:
            # 더 싸게 갈 수 있으면
            if d + cost < dist[nxt]:
                # 비용 갱신
                dist[nxt] = d + cost
                # 후보에 추가
                heapq.heappush(heap, (dist[nxt], nxt))

    # 목적지의 최소 비용
    return dist[end]
