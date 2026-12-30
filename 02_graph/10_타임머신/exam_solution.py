# =====================================================================
#  [BOJ 11657] 타임머신 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/11657
# =====================================================================

# [흐름도]
#   [준비] dist[1]=0, 나머지 INF
#      ▼
#   ┌▶ 반복 i = 0 .. n-1
#   │   모든 간선 완화
#   │   ◇ i 가 마지막인데 줄어들었나? ── 예 ──▶ [답] -1 (음수 사이클)
#   │   ◇ 변화가 없었나? ── 예 ─▶ 반복 종료
#   └────
#      ▼
#   [답] 2..n 번 거리 (INF 는 -1)

def solution(n, edges):
    # 도달 불가 표시
    INF = float("inf")
    # 1번 도시에서의 최단 시간
    dist = [INF] * (n + 1)
    # 출발점
    dist[1] = 0

    # n-1번이면 충분하고, 마지막 1번은 사이클 검사용
    for i in range(n):
        # 이번 반복에서 바뀐 값이 있는가
        updated = False
        # 모든 버스 노선을 확인
        for a, b, c in edges:
            # a 에 도달할 수 있고, 거쳐 가면 b 가 더 빨라지는 경우
            if dist[a] != INF and dist[a] + c < dist[b]:
                # b 의 시간 갱신
                dist[b] = dist[a] + c
                # 변화 발생
                updated = True
                # n번째 반복에서도 줄었다면
                if i == n - 1:
                    # 무한히 시간을 되돌릴 수 있다
                    return -1
        # 한 바퀴 동안 변화가 없으면
        if not updated:
            # 결과가 확정되었다
            break

    # 2번 도시부터 출력
    return [d if d != INF else -1 for d in dist[2:]]
