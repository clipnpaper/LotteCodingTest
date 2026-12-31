# =====================================================================
#  [PGS 42626] 더 맵게 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42626
# =====================================================================

# [흐름도]
#   [최소 힙] 만들기
#      ▼
#   ┌▶ ◇ 최솟값 >= K ? ── 예 ──▶ [답] 섞은 횟수
#   │   ◇ 음식이 1개뿐? ── 예 ──▶ [답] -1
#   │   두 개 꺼내 (첫째 + 둘째*2) 를 다시 넣기
#   └──── count += 1

# 힙
import heapq


def solution(scoville, K):
    # 원본을 보존하는 복사
    heap = list(scoville)
    # heap[0] 이 항상 최솟값이 된다
    heapq.heapify(heap)
    # 섞은 횟수
    count = 0

    # 가장 안 매운 것이 기준 미달인 동안
    while heap[0] < K:
        # 섞을 재료가 부족하면
        if len(heap) < 2:
            # 불가능
            return -1
        # 가장 안 매운 것
        first = heapq.heappop(heap)
        # 두 번째로 안 매운 것
        second = heapq.heappop(heap)
        # 섞은 결과를 넣는다
        heapq.heappush(heap, first + second * 2)
        # 횟수 증가
        count += 1

    # 총 횟수
    return count
