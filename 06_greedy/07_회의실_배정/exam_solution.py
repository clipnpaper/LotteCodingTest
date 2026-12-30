# =====================================================================
#  [BOJ 1931] 회의실 배정 - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/1931
# =====================================================================

def solution(meetings):
    # (끝, 시작) 순 정렬
    ordered = sorted(meetings, key=lambda m: (m[1], m[0]))
    count, last_end = 0, 0

    for start, end in ordered:
        if start >= last_end:
            count += 1
            last_end = end

    return count
