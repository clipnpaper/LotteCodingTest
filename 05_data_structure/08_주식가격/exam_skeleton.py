# =====================================================================
#  [PGS 42584] 주식가격 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42584
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 5 8 -s
# =====================================================================

def solution(prices):
    n = len(prices)
    answer = [0] * n
    stack = []

    for i, price in enumerate(prices):
        # TODO ① : 맨 위 시점의 가격이 떨어졌는가
        while stack and __1__:
            j = stack.pop()
            # TODO ② : 버틴 시간
            answer[j] = __2__
        # TODO ③ : 가격이 아니라 무엇을 저장?
        __3__

    for j in stack:
        answer[j] = n - 1 - j

    return answer
