# =====================================================================
#  [PGS 42586] 기능개발 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42586
# =====================================================================

# [흐름도]
#   ┌▶ 기능 (진도, 속도)
#   │   days = 남은 작업 / 속도 (올림)
#   │   ◇ days > 현재 배포일? ├ 예   : 새 배포 묶음 시작
#   │                         └ 아니오: 현재 묶음에 +1
#   └────
#      ▼
#   [답] 묶음별 개수

def solution(progresses, speeds):
    # 배포별 기능 수
    answer = []
    # 현재 묶음이 배포되는 날
    release_day = 0

    # 앞 기능부터
    for p, s in zip(progresses, speeds):
        # 완료까지 필요한 일수
        days = -(-(100 - p) // s)
        # 앞 묶음 배포일까지 못 끝내면
        if days > release_day:
            # 새 배포일
            release_day = days
            # 새 묶음에 1개
            answer.append(1)
        else:
            # 앞 기능과 함께 나간다
            answer[-1] += 1

    # 결과
    return answer
