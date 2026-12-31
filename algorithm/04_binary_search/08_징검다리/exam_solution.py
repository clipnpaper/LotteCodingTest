# =====================================================================
#  [PGS 43236] 징검다리 - 정답 코드
#  난이도 : 프로그래머스 Lv.4
#  https://school.programmers.co.kr/learn/courses/30/lessons/43236
# =====================================================================

# [흐름도]
#   [정렬] 바위 + 도착점
#      ▼
#   ┌▶ mid = 목표 최소 거리
#   │   바위를 순서대로: 직전 위치와 mid 미만이면 제거, 아니면 남김
#   │   ◇ 제거 수 <= n ? ├ 예   : 답 기록, mid 늘리기
#   │                    └ 아니오: mid 줄이기
#   └──── lo <= hi 동안
#      ▼
#   [답] answer

def solution(distance, rocks, n):
    # 도착점을 마지막 지점으로 추가
    points = sorted(rocks) + [distance]
    # 최소 거리의 범위
    lo, hi = 1, distance
    # 정답
    answer = 0

    # 범위가 남은 동안
    while lo <= hi:
        # 목표 거리
        mid = (lo + hi) // 2
        # 제거한 수, 직전에 남긴 위치(출발점 0)
        removed, prev = 0, 0
        # 지점을 순서대로
        for p in points:
            # 간격이 목표보다 좁으면
            if p - prev < mid:
                # 이 바위를 없앤다
                removed += 1
            else:
                # 남기고 기준을 옮긴다
                prev = p

        # n 개 이하로 제거해 달성 가능
        if removed <= n:
            # 기록
            answer = mid
            # 더 큰 거리 시도
            lo = mid + 1
        else:
            # 거리를 줄인다
            hi = mid - 1
    # 최소 거리의 최댓값
    return answer
