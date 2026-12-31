# =====================================================================
#  [PGS 42897] 도둑질 - 정답 코드
#  난이도 : 프로그래머스 Lv.4
#  https://school.programmers.co.kr/learn/courses/30/lessons/42897
# =====================================================================

# [흐름도]
#   [원형 문제를 일자 2개로 분리]
#      ├─ rob(마지막 집 제외)
#      └─ rob(첫 집 제외)
#      ▼
#   [답] 둘 중 큰 값
#
#   rob(houses):
#      prev2 = 0, prev1 = 0
#      ┌▶ 현재 집 금액 m
#      │   새 최대 = max(안 털기 prev1, 털기 prev2 + m)
#      │   prev2 ← prev1,  prev1 ← 새 최대
#      └──
#      반환 prev1

def solution(money):
    # 일렬로 놓인 집들에서 훔칠 수 있는 최대 금액
    def rob(houses):
        # prev2: 두 집 전까지의 최대, prev1: 직전 집까지의 최대
        prev2, prev1 = 0, 0
        # 왼쪽 집부터 하나씩 결정
        for m in houses:
            # 건너뛰면 prev1, 털면 직전 집은 못 털었으므로 prev2 + m
            prev2, prev1 = prev1, max(prev1, prev2 + m)
        # 마지막 집까지 고려한 최대
        return prev1

    # 첫 집과 마지막 집은 이웃이므로 둘 중 하나는 반드시 뺀다
    return max(rob(money[:-1]), rob(money[1:]))
