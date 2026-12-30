# =====================================================================
#  [PGS 42897] 도둑질 - 정답 코드
#  난이도 : 프로그래머스 Lv.4
#  https://school.programmers.co.kr/learn/courses/30/lessons/42897
# =====================================================================

def solution(money):
    # 일직선으로 놓인 집에서의 최대 금액
    def rob(houses):
        prev2, prev1 = 0, 0  # 전전 집까지의 최대, 직전 집까지의 최대
        for m in houses:
            # 현재 집을 건너뛰기 vs 털기
            prev2, prev1 = prev1, max(prev1, prev2 + m)
        return prev1

    # 원형이므로 첫 집과 마지막 집 중 하나는 반드시 제외
    return max(rob(money[:-1]), rob(money[1:]))
