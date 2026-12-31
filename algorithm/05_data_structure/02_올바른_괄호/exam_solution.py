# =====================================================================
#  [PGS 12909] 올바른 괄호 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/12909
# =====================================================================

# [흐름도]
#   ┌▶ 문자 하나
#   │   ◇ "(" ? ── 예 ─▶ push
#   │       │아니오 ")"
#   │   ◇ 스택이 비었나? ── 예 ──▶ [답] False
#   │   pop
#   └────
#      ▼
#   [답] 스택이 비었으면 True

def solution(s):
    # 짝을 기다리는 여는 괄호
    stack = []
    # 왼쪽부터
    for ch in s:
        # 여는 괄호면
        if ch == "(":
            # 보관
            stack.append(ch)
        else:
            # 닫는 괄호인데 짝이 없으면
            if not stack:
                # 즉시 실패
                return False
            # 짝 하나 완성
            stack.pop()
    # 남은 여는 괄호가 없어야 한다
    return not stack
