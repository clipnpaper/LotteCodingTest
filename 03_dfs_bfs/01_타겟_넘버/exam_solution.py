# =====================================================================
#  [PGS 43165] 타겟 넘버 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/43165
# =====================================================================

# [흐름도]
#   dfs(i, total)
#      ◇ i == 숫자 개수 ? ── 예 ─▶ total == target 이면 1, 아니면 0
#      │아니오
#      ├─ dfs(i+1, total + numbers[i])
#      └─ dfs(i+1, total - numbers[i])
#      ▼
#      두 결과의 합 반환
#
#   [답] dfs(0, 0)

def solution(numbers, target):
    # i 번째 수부터 부호를 정할 때 성공하는 경우의 수
    def dfs(i, total):
        # 모든 수의 부호를 정했다
        if i == len(numbers):
            # 목표와 같으면 1가지 성공
            return 1 if total == target else 0
        # 더하는 가지와 빼는 가지의 성공 수를 합친다
        return dfs(i + 1, total + numbers[i]) + dfs(i + 1, total - numbers[i])

    # 아직 아무것도 안 고른 상태에서 시작
    return dfs(0, 0)
