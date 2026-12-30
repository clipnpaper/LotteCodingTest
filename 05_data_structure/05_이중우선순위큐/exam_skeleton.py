# =====================================================================
#  [PGS 42628] 이중우선순위큐 - 빈칸 채우기 (20칸)
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/42628
#  빈칸 : __1__ 은 TODO (1) 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 5 5 -s
# =====================================================================

# TODO (1) : 가져올 모듈/도구 이름
import __1__


def solution(operations):
    # TODO (2) : min_heap, max_heap 의 값
    min_heap, max_heap = __2__
    # TODO (3) : 제거 기록
    removed = __3__

    def clean(heap):
        # TODO (4) : 언제까지 반복할까
        while __4__:
            # TODO (5) : 우선순위 큐에서 꺼내기
            __5__

    # TODO (6) : 무엇을 순회할까
    for i, op in __6__:
        # TODO (7) : cmd, num 의 값
        cmd, num = __7__
        # TODO (8) : num 의 값
        num = __8__
        # TODO (9) : 어떤 조건일까
        if __9__:
            # TODO (10) : 우선순위 큐에 넣기
            __10__
            # TODO (11) : 우선순위 큐에 넣기
            __11__
        else:
            # TODO (12) : 우선순위 큐
            heap = __12__
            # TODO (13) : 삭제된 항목 정리
            __13__
            # TODO (14) : 어떤 조건일까
            if __14__:
                # TODO (15) : 집합에 기록
                __15__

    # TODO (16) : 삭제된 항목 정리
    __16__
    # TODO (17) : 삭제된 항목 정리
    __17__
    # TODO (18) : 어떤 조건일까
    if __18__:
        # TODO (19) : 무엇을 반환할까
        return __19__
    # TODO (20) : 무엇을 반환할까
    return __20__
