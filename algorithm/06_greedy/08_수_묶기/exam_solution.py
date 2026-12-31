# =====================================================================
#  [BOJ 1744] 수 묶기 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/1744
# =====================================================================

# [흐름도]
#   [분류] 2 이상 / 0 이하 / 1
#      ▼
#   1 은 그대로 더함
#      ▼
#   ┌▶ 각 그룹 (양수 큰 순, 0 이하 작은 순)
#   │   앞에서 둘씩 곱해 더하기
#   │   ◇ 홀수 개? ── 예 ─▶ 마지막 하나는 그대로 더함
#   └────
#      ▼
#   [답] total

def solution(numbers):
    # 2 이상은 큰 수끼리 곱할수록 이득
    positive = sorted((x for x in numbers if x > 1), reverse=True)
    # 음수끼리 곱하면 양수, 0 은 남는 음수를 없애 준다
    others = sorted(x for x in numbers if x <= 0)
    # 1 은 곱하면 손해
    total = sum(x for x in numbers if x == 1)

    # 두 그룹에 같은 규칙 적용
    for group in (positive, others):
        # 두 개씩 짝짓기
        for i in range(0, len(group) - 1, 2):
            # 곱해서 더한다
            total += group[i] * group[i + 1]
        # 짝이 안 맞으면
        if len(group) % 2 == 1:
            # 남은 하나를 더한다
            total += group[-1]

    # 최댓값
    return total
