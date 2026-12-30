# =====================================================================
#  [PGS 42626] 더 맵게 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42626
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 5 7 -s
# =====================================================================

import heapq


def solution(scoville, K):
    heap = list(scoville)
    # TODO ① : 리스트를 힙으로
    __1__
    count = 0

    # TODO ② : 가장 작은 값이 기준 미달인 동안
    while __2__:
        if len(heap) < 2:
            return -1
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        # TODO ③ : 섞은 음식을 다시 넣기
        __3__
        count += 1

    return count
