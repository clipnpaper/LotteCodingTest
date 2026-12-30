# =====================================================================
#  [BOJ 1202] 보석 도둑 - 정답 코드
#  난이도 : 백준 골드 2
#  https://www.acmicpc.net/problem/1202
# =====================================================================

# [흐름도]
#   [정렬] 보석은 무게순, 가방은 작은 것부터
#      ▼
#   ┌▶ 가방 하나
#   │   들어가는 보석을 모두 최대 힙에 (가격)
#   │   ◇ 힙에 있으면 가장 비싼 것을 담음
#   └──── 남은 후보는 다음 가방에서도 유효
#      ▼
#   [답] total

# 힙
import heapq


def solution(jewels, bags):
    # 가벼운 보석부터
    jewels = sorted(jewels)
    # 후보 보석 가격 (음수로 저장해 최대 힙)
    candidates = []
    # 가격 합, 다음에 확인할 보석 번호
    total, i = 0, 0

    # 작은 가방부터
    for bag in sorted(bags):
        # 이 가방에 들어가는 새 보석
        while i < len(jewels) and jewels[i][0] <= bag:
            # 후보에 추가
            heapq.heappush(candidates, -jewels[i][1])
            # 다음 보석
            i += 1
        # 후보가 있으면
        if candidates:
            # 가장 비싼 것을 선택
            total += -heapq.heappop(candidates)

    # 최대 가격 합
    return total
