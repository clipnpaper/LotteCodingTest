# =====================================================================
#  [PGS 42885] 구명보트 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42885
# =====================================================================

def solution(people, limit):
    people = sorted(people)
    light, heavy = 0, len(people) - 1
    boats = 0

    while light <= heavy:
        if people[light] + people[heavy] <= limit:
            light += 1
        heavy -= 1  # 무거운 사람은 항상 탑승
        boats += 1

    return boats
