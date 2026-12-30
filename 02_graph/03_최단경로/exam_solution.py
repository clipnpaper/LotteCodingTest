# =====================================================================
#  [BOJ 1753] 최단경로 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/1753
# =====================================================================

# [흐름도]
#   [준비] 인접 리스트, dist=INF, dist[k]=0, 힙=[(0,k)]
#      ▼
#   ┌▶ ◇ 힙이 비었는가? ── 예 ──▶ [답] dist (INF 는 "INF")
#   │   (d, now) = 가장 가까운 항목 꺼냄
#   │   ◇ d > dist[now] ? ── 예 ─▶ 낡은 항목, 버림
#   │   now 의 이웃마다
#   │       cost = d + w
#   │       ◇ cost < dist[nxt] ? ── 예 ─▶ 갱신 후 힙에 넣기
#   └──── 반복

# 최소값을 빠르게 꺼내는 우선순위 큐
import heapq


def solution(V, edges, k):
    # graph[u] : (도착 정점, 가중치) 목록
    graph = [[] for _ in range(V + 1)]
    # 간선 입력
    for u, v, w in edges:
        # 방향 그래프라 u→v 만 등록
        graph[u].append((v, w))

    # 아직 갈 수 없다는 표시
    INF = float("inf")
    # dist[x] : 지금까지 찾은 k→x 최단 거리
    dist = [INF] * (V + 1)
    # 자기 자신까지는 0
    dist[k] = 0
    # (거리, 정점). 거리가 작은 것이 먼저 나온다
    heap = [(0, k)]

    # 확인할 후보가 있는 동안
    while heap:
        # 현재 가장 가까운 정점
        d, now = heapq.heappop(heap)
        # 더 짧은 거리로 이미 갱신된 적이 있다면
        if d > dist[now]:
            # 다시 처리할 필요가 없다
            continue
        # now 에서 나가는 간선
        for nxt, w in graph[now]:
            # now 를 거쳐 nxt 로 가는 거리
            cost = d + w
            # 기존보다 짧은 길을 발견
            if cost < dist[nxt]:
                # 최단 거리 갱신
                dist[nxt] = cost
                # 이 정점을 거쳐 다시 퍼져 나가도록 후보에 추가
                heapq.heappush(heap, (cost, nxt))

    # 1번 정점부터 결과 정리, 도달 못 하면 "INF"
    return [d if d != INF else "INF" for d in dist[1:]]
