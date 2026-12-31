# =====================================================================
#  [PGS 43236] 징검다리 - 빈칸 채우기 (15칸)
#  난이도 : 프로그래머스 Lv.4
#  https://school.programmers.co.kr/learn/courses/30/lessons/43236
#  빈칸 : __1__ 은 TODO (1) 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 4 8 -s
# =====================================================================

def solution(distance, rocks, n):
    # TODO (1) : 마지막 지점도 거리 계산에 포함
    points = __1__
    # TODO (2) : lo, hi 의 값
    lo, hi = __2__
    # TODO (3) : 정답을 담을 변수
    answer = __3__

    # TODO (4) : 언제까지 반복할까
    while __4__:
        # TODO (5) : 범위의 가운데
        mid = __5__
        # TODO (6) : removed, prev 의 값
        removed, prev = __6__
        # TODO (7) : 무엇을 순회할까
        for p in __7__:
            # TODO (8) : 너무 가까움
            if __8__:
                # TODO (9) : removed 를 누적/갱신하는 한 줄
                __9__
            else:
                # TODO (10) : 바위를 남기면 기준이 이동
                prev = __10__

        # TODO (11) : 허용 범위 안
        if __11__:
            # TODO (12) : 정답을 담을 변수
            answer = __12__
            # TODO (13) : 탐색 범위의 시작
            lo = __13__
        else:
            # TODO (14) : 탐색 범위의 끝
            hi = __14__
    # TODO (15) : 무엇을 반환할까
    return __15__
