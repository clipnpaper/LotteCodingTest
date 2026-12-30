# =====================================================================
#  [PGS 42884] 단속카메라 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/42884
# =====================================================================

def solution(routes):
    camera = float("-inf")  # 마지막으로 설치한 카메라 위치
    count = 0

    for start, end in sorted(routes, key=lambda r: r[1]):
        if start > camera:
            count += 1
            camera = end

    return count
