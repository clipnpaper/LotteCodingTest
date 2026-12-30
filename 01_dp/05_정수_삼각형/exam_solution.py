# =====================================================================
#  [PGS 43105] 정수 삼각형 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/43105
# =====================================================================

def solution(triangle):
    # best[j] : 현재 층의 j 위치에서 바닥까지 내려갈 때의 최대 합
    best = triangle[-1][:]

    # 아래에서 두 번째 층부터 위로 올라간다
    for i in range(len(triangle) - 2, -1, -1):
        for j in range(i + 1):
            # 두 자식 중 큰 쪽을 골라 내 값에 더한다
            best[j] = triangle[i][j] + max(best[j], best[j + 1])

    return best[0]
