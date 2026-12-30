# =====================================================================
#  [PGS 42628] 이중우선순위큐 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/42628
# =====================================================================

import heapq


def solution(operations):
    min_heap, max_heap = [], []
    removed = set()  # 이미 삭제된 항목의 번호

    def clean(heap):  # 맨 위의 삭제된 항목을 버린다
        while heap and heap[0][1] in removed:
            heapq.heappop(heap)

    for i, op in enumerate(operations):
        cmd, num = op.split()
        num = int(num)
        if cmd == "I":
            heapq.heappush(min_heap, (num, i))
            heapq.heappush(max_heap, (-num, i))
        else:
            heap = max_heap if num == 1 else min_heap
            clean(heap)
            if heap:
                removed.add(heapq.heappop(heap)[1])

    clean(min_heap)
    clean(max_heap)
    if not min_heap:
        return [0, 0]
    return [-max_heap[0][0], min_heap[0][0]]
