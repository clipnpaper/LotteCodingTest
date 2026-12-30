# =====================================================================
#  [BOJ 11404] 플로이드 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/11404
# =====================================================================

# [흐름도]
#   [준비] d = INF, 자기 자신 0, 버스 비용 반영(중복은 최소)
#      ▼
#   ┌▶ 경유 도시 k
#   │   모든 (i, j) 에 대해
#   │   ◇ i→k→j 가 더 싼가? ── 예 ─▶ d[i][j] 갱신
#   └──── 다음 k
#      ▼
#   [답] INF 를 0 으로 바꿔 반환

def solution(n, buses):
    # 경로가 없다는 표시
    INF = float("inf")
    # d[i][j] : i 에서 j 까지의 최소 비용
    d = [[INF] * n for _ in range(n)]
    # 대각선
    for i in range(n):
        # 제자리 이동 비용은 0
        d[i][i] = 0

    # 노선 입력
    for a, b, c in buses:
        # 같은 구간의 노선이 여러 개면 가장 싼 것을 남긴다
        d[a - 1][b - 1] = min(d[a - 1][b - 1], c)

    # k 번 도시까지를 경유지로 허용
    for k in range(n):
        # 출발 도시
        for i in range(n):
            # 도착 도시
            for j in range(n):
                # k 를 거치는 편이 더 싼지 비교
                if d[i][k] + d[k][j] < d[i][j]:
                    # 더 싼 비용으로 갱신
                    d[i][j] = d[i][k] + d[k][j]

    # 출력 형식: 갈 수 없는 곳은 0
    return [[0 if x == INF else x for x in row] for row in d]
