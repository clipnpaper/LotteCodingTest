# =====================================================================
#  [PGS 42883] 큰 수 만들기 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42883
# =====================================================================

# [흐름도]
#   ┌▶ 숫자 d
#   │   ┌▶ 지울 기회 있고 스택 끝 < d ?  → pop, k -= 1
#   │   └──
#   │   d push
#   └────
#      ▼
#   [답] 스택 앞에서 (길이 - 남은 k) 자리

def solution(number, k):
    # 만들어 가는 큰 수
    stack = []
    # 왼쪽 자리부터
    for d in number:
        # 앞자리가 새 숫자보다 작으면 버리는 것이 이득
        while k > 0 and stack and stack[-1] < d:
            # 작은 숫자 제거
            stack.pop()
            # 기회 1회 사용
            k -= 1
        # 현재 숫자를 채택
        stack.append(d)

    # 못 지운 개수만큼 뒤(작은 쪽)를 자른다
    return "".join(stack[:len(stack) - k])
