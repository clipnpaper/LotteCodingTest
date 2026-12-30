# =====================================================================
#  [PGS 42895] N으로 표현 - 빈칸 채우기 (4칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42895
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 1 7 -s
# =====================================================================

def solution(N, number):
    dp = [set() for _ in range(9)]

    for k in range(1, 9):
        # TODO ① : 문자열 반복을 이용
        dp[k].add(__1__)

        for i in range(1, k):
            for a in dp[i]:
                # TODO ② : 사용 횟수의 합이 k
                for b in dp[__2__]:
                    dp[k].add(a + b)
                    dp[k].add(a - b)
                    dp[k].add(a * b)
                    if b != 0:
                        # TODO ③ : 몫만 취하는 연산자
                        dp[k].add(__3__)

        # TODO ④ : 목표를 만들었는지
        if __4__:
            return k

    return -1
