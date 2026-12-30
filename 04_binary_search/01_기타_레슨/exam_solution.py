# =====================================================================
#  [BOJ 2343] 기타 레슨 - 정답 코드
#  난이도 : 백준 실버 1
#  https://www.acmicpc.net/problem/2343
# =====================================================================

def solution(lessons, m):
    lo, hi = max(lessons), sum(lessons)  # 크기의 범위

    while lo < hi:
        mid = (lo + hi) // 2
        count, total = 1, 0  # 사용한 장 수, 현재 장에 담긴 길이
        for x in lessons:
            if total + x > mid:  # 넘치면 새 블루레이
                count += 1
                total = 0
            total += x
        if count <= m:
            hi = mid  # 가능하므로 더 작게
        else:
            lo = mid + 1

    return lo
