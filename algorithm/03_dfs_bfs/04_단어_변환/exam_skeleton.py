# =====================================================================
#  [PGS 43163] 단어 변환 - 빈칸 채우기 (16칸)
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/43163
#  빈칸 : __1__ 은 TODO (1) 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 3 4 -s
# =====================================================================

# TODO (1) : 가져올 모듈/도구 이름
from collections import __1__


def solution(begin, target, words):
    # TODO (2) : 애초에 불가능한 경우
    if __2__:
        # TODO (3) : 무엇을 반환할까
        return __3__

    # TODO (4) : 탐색 대기열과 시작 항목
    queue = __4__
    # TODO (5) : 방문 기록
    visited = __5__

    # TODO (6) : 언제까지 반복할까
    while __6__:
        # TODO (7) : word, count 의 값
        word, count = __7__
        # TODO (8) : 어떤 조건일까
        if __8__:
            # TODO (9) : 무엇을 반환할까
            return __9__
        # TODO (10)(11) : 꺼내 담을 변수 / 무엇을 순회할까
        for __10__ in __11__:
            # TODO (12) : 같은 위치끼리 비교
            diff = __12__
            # TODO (13) : 변환 가능 조건
            if __13__:
                # TODO (14) : 집합에 기록
                __14__
                # TODO (15) : 뒤에 추가할 것
                __15__

    # TODO (16) : 무엇을 반환할까
    return __16__
