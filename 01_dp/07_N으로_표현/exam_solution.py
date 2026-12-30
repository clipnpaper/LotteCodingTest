# =====================================================================
#  [PGS 42895] N으로 표현 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/42895
# =====================================================================

def solution(N, number):
    # dp[k] : N 을 k번 사용해 만들 수 있는 모든 값
    dp = [set() for _ in range(9)]

    for k in range(1, 9):
        # N, NN, NNN ... 처럼 이어 붙인 수
        dp[k].add(int(str(N) * k))

        # k번 = i번으로 만든 값 (연산) k-i번으로 만든 값
        for i in range(1, k):
            for a in dp[i]:
                for b in dp[k - i]:
                    dp[k].add(a + b)
                    dp[k].add(a - b)
                    dp[k].add(a * b)
                    if b != 0:  # 0으로 나누기 방지
                        dp[k].add(a // b)

        if number in dp[k]:
            return k

    return -1
