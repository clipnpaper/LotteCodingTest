# =====================================================================
#  [PGS 42587] 프로세스 - 빈칸 채우기 (10칸)
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42587
#  빈칸 : __1__ 은 TODO (1) 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 5 4 -s
# =====================================================================

# TODO (1) : 가져올 모듈/도구 이름
from collections import __1__


def solution(priorities, location):
    # TODO (2) : (원래 위치, 우선순위) 쌍
    queue = __2__
    # TODO (3) : order 의 값
    order = __3__

    # TODO (4) : 언제까지 반복할까
    while __4__:
        # TODO (5) : idx, p 의 값
        idx, p = __5__
        # TODO (6) : 더 급한 것이 있는가
        if __6__:
            # TODO (7) : 뒤로 보내기
            __7__
        else:
            # TODO (8) : order 를 누적/갱신하는 한 줄
            __8__
            # TODO (9) : 내가 찾던 프로세스
            if __9__:
                # TODO (10) : 무엇을 반환할까
                return __10__
