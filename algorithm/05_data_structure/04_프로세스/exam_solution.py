# =====================================================================
#  [PGS 42587] 프로세스 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42587
# =====================================================================

# [흐름도]
#   [큐] (원래 위치, 우선순위)
#      ▼
#   ┌▶ 맨 앞을 꺼냄
#   │   ◇ 더 높은 우선순위가 남았나? ├ 예   : 뒤로 다시 넣기
#   │                                └ 아니오: 실행 순번 +1
#   │                                     ◇ 내 위치? ── 예 ──▶ [답] 순번
#   └────

# 큐
from collections import deque


def solution(priorities, location):
    # 위치를 함께 저장해야 나중에 찾을 수 있다
    queue = deque(enumerate(priorities))
    # 실행된 프로세스 수
    order = 0

    # 큐가 빌 때까지
    while queue:
        # 맨 앞 프로세스
        idx, p = queue.popleft()
        # 대기 중에 더 급한 것이 있으면
        if any(p < other for _, other in queue):
            # 뒤로 보낸다
            queue.append((idx, p))
        else:
            # 실행
            order += 1
            # 찾던 프로세스라면
            if idx == location:
                # 몇 번째 실행인지 반환
                return order
