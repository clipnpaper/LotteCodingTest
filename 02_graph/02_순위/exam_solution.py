# =====================================================================
#  [PGS 49191] 순위 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/49191
# =====================================================================

def solution(n, results):
    # win[a][b] : a 가 b 를 이긴다고 확정할 수 있는가
    win = [[False] * n for _ in range(n)]
    for a, b in results:
        win[a - 1][b - 1] = True

    # 경유 선수 k 를 가장 바깥 반복문에 둔다
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if win[i][k] and win[k][j]:
                    win[i][j] = True

    answer = 0
    for i in range(n):
        # 이겼거나 졌거나, 관계가 확정된 상대의 수
        known = sum(win[i][j] or win[j][i] for j in range(n))
        if known == n - 1:
            answer += 1
    return answer
