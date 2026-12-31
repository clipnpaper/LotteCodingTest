# =====================================================================
#  [BOJ 1715] 카드 정렬하기 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/1715
# =====================================================================

# [흐름도]
#   [최소 힙] 만들기
#      ▼
#   ┌▶ 묶음이 2개 이상?
#   │   가장 작은 두 개 꺼내 합침
#   │   비용에 더하고 다시 넣기
#   └────
#      ▼
#   [답] total

# 힙
import heapq


def solution(cards):
    # 복사본
    heap = list(cards)
    # 힙 구조로 변환
    heapq.heapify(heap)
    # 총 비교 횟수
    total = 0

    # 하나로 합쳐질 때까지
    while len(heap) > 1:
        # 작은 것부터 합쳐야 큰 수가 덜 반복된다
        merged = heapq.heappop(heap) + heapq.heappop(heap)
        # 이번 비교 비용
        total += merged
        # 합친 묶음도 다시 후보
        heapq.heappush(heap, merged)

    # 최소 비교 횟수
    return total
