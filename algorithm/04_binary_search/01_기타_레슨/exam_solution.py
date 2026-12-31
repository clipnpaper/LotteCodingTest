# =====================================================================
#  [BOJ 2343] 기타 레슨 - 정답 코드
#  난이도 : 백준 실버 1
#  https://www.acmicpc.net/problem/2343
# =====================================================================

# [흐름도]
#   [범위] lo = 가장 긴 강의, hi = 전체 합
#      ▼
#   ┌▶ ◇ lo < hi ?
#   │   mid = 블루레이 크기 후보
#   │   순서대로 담으며 필요한 장 수 count 계산
#   │   ◇ count <= m ?  ├ 예   : hi = mid (더 작게)
#   │                   └ 아니오: lo = mid+1 (더 크게)
#   └────
#      ▼
#   [답] lo

def solution(lessons, m):
    # 크기가 가장 긴 강의보다 작으면 담을 수 없고, 전체 합이면 1장으로 충분
    lo, hi = max(lessons), sum(lessons)

    # 후보가 둘 이상인 동안
    while lo < hi:
        # 중간 크기를 시험
        mid = (lo + hi) // 2
        # 첫 장을 연 상태
        count, total = 1, 0
        # 강의를 순서대로
        for x in lessons:
            # 지금 장에 넣으면 넘치는가
            if total + x > mid:
                # 새 장을 꺼낸다
                count += 1
                # 새 장은 비어 있다
                total = 0
            # 강의를 담는다
            total += x
        # m 장 이내로 가능하면
        if count <= m:
            # mid 는 정답 후보
            hi = mid
        else:
            # 크기가 부족하다
            lo = mid + 1

    # 가능한 최소 크기
    return lo
