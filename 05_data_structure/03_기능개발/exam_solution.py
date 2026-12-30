# =====================================================================
#  [PGS 42586] 기능개발 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42586
# =====================================================================

def solution(progresses, speeds):
    answer = []
    release_day = 0  # 현재 배포 묶음의 배포일

    for p, s in zip(progresses, speeds):
        days = -(-(100 - p) // s)
        if days > release_day:
            release_day = days
            answer.append(1)  # 새 묶음
        else:
            answer[-1] += 1

    return answer
