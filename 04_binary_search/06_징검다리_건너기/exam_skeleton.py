# =====================================================================
#  [PGS 64062] 징검다리 건너기 - 빈칸 채우기 (15칸)
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/64062
#  빈칸 : __1__ 은 TODO (1) 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 4 6 -s
# =====================================================================

def solution(stones, k):
    def can_cross(x):
        # TODO (1) : gap 의 값
        gap = __1__
        # TODO (2) : 무엇을 순회할까
        for s in __2__:
            # TODO (3) : x번째 사람에게는 이미 사라진 돌
            if __3__:
                # TODO (4) : gap 를 누적/갱신하는 한 줄
                __4__
                # TODO (5) : 뛰어넘을 수 없는 간격
                if __5__:
                    # TODO (6) : 무엇을 반환할까
                    return __6__
            else:
                # TODO (7) : 연속이 끊김
                gap = __7__
        # TODO (8) : 무엇을 반환할까
        return __8__

    # TODO (9) : lo, hi 의 값
    lo, hi = __9__
    # TODO (10) : 언제까지 반복할까
    while __10__:
        # TODO (11) : 범위의 가운데
        mid = __11__
        # TODO (12) : 어떤 조건일까
        if __12__:
            # TODO (13) : mid 명은 가능
            lo = __13__
        else:
            # TODO (14) : 탐색 범위의 끝
            hi = __14__
    # TODO (15) : 무엇을 반환할까
    return __15__
