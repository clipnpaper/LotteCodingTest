# =====================================================================
#  [PGS 42584] 주식가격 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42584
# =====================================================================

def solution(prices):
    n = len(prices)
    answer = [0] * n
    stack = []  # 아직 가격이 떨어지지 않은 시점들

    for i, price in enumerate(prices):
        while stack and prices[stack[-1]] > price:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)

    # 끝까지 떨어지지 않은 시점
    for j in stack:
        answer[j] = n - 1 - j

    return answer
