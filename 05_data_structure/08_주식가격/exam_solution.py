# =====================================================================
#  [PGS 42584] 주식가격 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42584
# =====================================================================

# [흐름도]
#   [준비] answer, 빈 스택(인덱스)
#      ▼
#   ┌▶ 시점 i, 가격 price
#   │   ┌▶ 스택 맨 위 가격 > price 인 동안
#   │   │     j pop, answer[j] = i - j
#   │   └──
#   │   i push
#   └────
#      ▼
#   [남은 것] answer[j] = n-1-j

def solution(prices):
    # 기간
    n = len(prices)
    # 시점별 결과
    answer = [0] * n
    # 아직 가격이 안 떨어진 시점
    stack = []

    # 시간 순서대로
    for i, price in enumerate(prices):
        # 이전 시점의 가격이 지금보다 높으면 = 떨어졌다
        while stack and prices[stack[-1]] > price:
            # 그 시점을 꺼낸다
            j = stack.pop()
            # 버틴 시간
            answer[j] = i - j
        # 지금 시점도 대기
        stack.append(i)

    # 끝까지 안 떨어진 시점
    for j in stack:
        # 마지막 시각까지의 시간
        answer[j] = n - 1 - j

    # 결과
    return answer
