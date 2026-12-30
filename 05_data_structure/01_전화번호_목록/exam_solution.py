# =====================================================================
#  [PGS 42577] 전화번호 목록 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42577
# =====================================================================

def solution(phone_book):
    numbers = set(phone_book)  # 해시로 O(1) 조회

    for number in phone_book:
        prefix = ""
        for digit in number:
            prefix += digit
            if prefix in numbers and prefix != number:  # 자기 자신은 제외
                return False

    return True
