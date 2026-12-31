# =====================================================================
#  [PGS 42577] 전화번호 목록 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42577
# =====================================================================

# [흐름도]
#   [해시] 모든 번호를 집합에 저장
#      ▼
#   ┌▶ 번호 하나
#   │  ┌▶ 앞에서부터 접두어를 늘린다
#   │  │   ◇ 접두어가 다른 번호인가? ── 예 ──▶ [답] False
#   │  └──
#   └────
#      ▼
#   [답] True

def solution(phone_book):
    # 존재 여부를 빠르게 확인
    numbers = set(phone_book)

    # 번호를 하나씩
    for number in phone_book:
        # 만들어 갈 접두어
        prefix = ""
        # 한 글자씩
        for digit in number:
            # 접두어 늘리기
            prefix += digit
            # 접두어가 목록에 있고 자기 자신은 아니면
            if prefix in numbers and prefix != number:
                # 접두어 관계 발견
                return False

    # 접두어 관계 없음
    return True
