# =====================================================================
#  [BOJ 2110] 공유기 설치 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/2110
# =====================================================================

# [흐름도]
#   [정렬] 집 좌표
#      ▼
#   [이분 탐색] 최소 간격 d
#      ┌▶ installable(mid) : 앞에서부터 d 이상 떨어지면 설치
#      │   ◇ 개수 >= c ? ├ 예   : 답 기록, d 늘리기
#      │                 └ 아니오: d 줄이기
#      └──
#      ▼
#   [답] answer

def solution(houses, c):
    # 좌표순 정렬
    houses = sorted(houses)

    # 간격을 d 이상으로 할 때 설치 가능한 공유기 수
    def installable(d):
        # 첫 집에 설치하고 시작
        count, last = 1, houses[0]
        # 다음 집들
        for h in houses[1:]:
            # 마지막 공유기에서 충분히 멀면
            if h - last >= d:
                # 설치
                count += 1
                # 기준 위치 갱신
                last = h
        # 설치한 총 개수
        return count

    # 가능한 간격의 범위
    lo, hi = 1, houses[-1] - houses[0]
    # 최대 간격
    answer = 0
    # 범위가 남은 동안
    while lo <= hi:
        # 시험할 간격
        mid = (lo + hi) // 2
        # c 개를 놓을 수 있다면
        if installable(mid) >= c:
            # 기록하고
            answer = mid
            # 더 넓혀 본다
            lo = mid + 1
        else:
            # 너무 넓다
            hi = mid - 1
    # 가장 넓은 최소 간격
    return answer
