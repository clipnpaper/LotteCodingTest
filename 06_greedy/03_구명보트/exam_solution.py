# =====================================================================
#  [PGS 42885] 구명보트 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42885
# =====================================================================

# [흐름도]
#   [정렬] light=가장 가벼움, heavy=가장 무거움
#      ▼
#   ┌▶ ◇ 둘의 합 <= limit ? ── 예 ─▶ light 도 탑승 (light += 1)
#   │   heavy 는 항상 탑승 (heavy -= 1), 보트 +1
#   └──── light <= heavy 동안
#      ▼
#   [답] boats

def solution(people, limit):
    # 무게순
    people = sorted(people)
    # 양 끝 포인터
    light, heavy = 0, len(people) - 1
    # 보트 수
    boats = 0

    # 남은 사람이 있는 동안
    while light <= heavy:
        # 같이 탈 수 있다면
        if people[light] + people[heavy] <= limit:
            # 가벼운 사람 탑승
            light += 1
        # 무거운 사람 탑승
        heavy -= 1
        # 보트 1척 사용
        boats += 1

    # 최소 보트 수
    return boats
