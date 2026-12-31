# =====================================================================
#  [BOJ 11049] 행렬 곱셈 순서 - 빈칸 채우기 (6칸)
#  난이도 : 백준 골드 3
#  https://www.acmicpc.net/problem/11049
#  빈칸 : __1__ 은 TODO (1) 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 1 3 -s
# =====================================================================

def solution(matrices):
    # TODO (1) : 크기
    n = __1__
    # TODO (2) : DP 테이블의 크기와 초기값
    dp = __2__

    # TODO (3) : 무엇을 순회할까
    for length in __3__:
        # TODO (4) : 무엇을 순회할까
        for s in __4__:
            # TODO (5) : e 의 값
            e = __5__
            dp[s][e] = min(
                dp[s][k] + dp[k + 1][e] + matrices[s][0] * matrices[k][1] * matrices[e][1]
                for k in range(s, e)
            )

    # TODO (6) : 무엇을 반환할까
    return __6__
