# =====================================================================
#  [PGS 12906] 같은 숫자는 싫어 - 정답 코드
#  https://school.programmers.co.kr/learn/courses/30/lessons/12906
# =====================================================================

def solution(arr):
    stack = []
    for x in arr:
        # 스택이 비었거나 맨 위와 다를 때만 push
        if not stack or stack[-1] != x:
            stack.append(x)
    return stack
