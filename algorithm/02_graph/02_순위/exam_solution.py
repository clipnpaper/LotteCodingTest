# =====================================================================
#  [PGS 49191] 순위 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/49191
# =====================================================================

# [흐름도]
#   [준비] win 표 (전부 False) 에 경기 결과 기록
#      ▼
#   [전이] 모든 경유 선수 k 에 대해
#           i>k 이고 k>j 이면 i>j
#      ▼
#   ┌▶ 선수 i
#   │   승패를 아는 상대 수를 센다
#   │   ◇ n-1 명인가? ── 예 ─▶ answer += 1
#   └──
#      ▼
#   [답] answer

def solution(n, results):
    # win[a][b] = True : a 가 b 를 이긴다
    win = [[False] * n for _ in range(n)]
    # 주어진 경기 결과를 하나씩
    for a, b in results:
        # 선수 번호가 1부터라 1을 뺀다
        win[a - 1][b - 1] = True

    # k : 중간에 거쳐 가는 선수 (반드시 가장 바깥 반복)
    for k in range(n):
        # 이기는 쪽 후보
        for i in range(n):
            # 지는 쪽 후보
            for j in range(n):
                # i 가 k 를 이기고 k 가 j 를 이기면
                if win[i][k] and win[k][j]:
                    # i 가 j 를 이긴다고 추론
                    win[i][j] = True

    # 순위를 확정할 수 있는 선수 수
    answer = 0
    # 선수마다 검사
    for i in range(n):
        # True 는 1로 더해지므로 sum 이 곧 개수
        known = sum(win[i][j] or win[j][i] for j in range(n))
        # 나를 뺀 전원과의 우열을 알면 순위가 정해진다
        if known == n - 1:
            # 확정 선수 추가
            answer += 1
    # 확정 선수 수
    return answer
