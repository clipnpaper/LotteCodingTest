# =====================================================================
#  [PGS 42898] 등굣길 - 빈칸 채우기 (10칸)
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/42898
#  빈칸 : __1__ 은 TODO (1) 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 1 6 -s
# =====================================================================

def solution(m, n, puddles):
    # TODO (1) : MOD 의 값
    MOD = __1__
    # TODO (2) : water 의 값
    water = __2__

    # TODO (3) : DP 테이블의 크기와 초기값
    dp = __3__
    # TODO (4) : 출발점의 경로 수
    dp[1][1] = __4__

    # TODO (5) : 무엇을 순회할까
    for y in __5__:
        # TODO (6) : 무엇을 순회할까
        for x in __6__:
            # TODO (7) : 어떤 조건일까
            if __7__:
                continue
            # TODO (8) : 지나갈 수 없는 칸인지
            if __8__:
                continue
            # TODO (9) : 위 + 왼쪽, 나머지 연산
            dp[y][x] = __9__

    # TODO (10) : 무엇을 반환할까
    return __10__
