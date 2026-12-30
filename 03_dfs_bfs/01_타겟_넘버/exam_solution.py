# =====================================================================
#  [PGS 43165] 타겟 넘버 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/43165
# =====================================================================

def solution(numbers, target):
    # dfs(i, total) : i번째 수부터 결정할 때 target 을 만드는 방법의 수
    def dfs(i, total):
        if i == len(numbers):
            return 1 if total == target else 0
        # 더하는 경우 + 빼는 경우
        return dfs(i + 1, total + numbers[i]) + dfs(i + 1, total - numbers[i])

    return dfs(0, 0)
