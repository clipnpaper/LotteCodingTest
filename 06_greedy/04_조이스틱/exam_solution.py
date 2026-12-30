# =====================================================================
#  [PGS 42860] 조이스틱 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42860
# =====================================================================

def solution(name):
    n = len(name)
    # 상하 : A 에서 올라가기 vs Z 쪽으로 내려가기
    updown = sum(min(ord(c) - ord("A"), ord("Z") - ord(c) + 1) for c in name)

    # 좌우 : 기본은 오른쪽으로만 이동
    move = n - 1
    for i in range(n):
        nxt = i + 1
        # i 다음에 이어지는 A 구간 건너뛰기
        while nxt < n and name[nxt] == "A":
            nxt += 1
        tail = n - nxt  # A 구간 뒤에 남은 길이
        # (i까지 갔다 되돌아 뒤쪽 처리) 또는 (뒤쪽 먼저 처리 후 앞쪽)
        move = min(move, 2 * i + tail, i + 2 * tail)

    return updown + move
