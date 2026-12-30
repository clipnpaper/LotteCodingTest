# =====================================================================
#  [PGS 42587] 프로세스 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42587
# =====================================================================

from collections import deque


def solution(priorities, location):
    queue = deque(enumerate(priorities))
    order = 0

    while queue:
        idx, p = queue.popleft()
        if any(p < other for _, other in queue):
            queue.append((idx, p))
        else:
            order += 1  # 실행
            if idx == location:
                return order
