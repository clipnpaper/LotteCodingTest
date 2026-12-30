# =====================================================================
#  [PGS 42860] 조이스틱 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42860
# =====================================================================

# [흐름도]
#   [상하] 글자마다 min(위로, 아래로) 를 모두 더함
#      ▼
#   [좌우] 기본값 n-1 (오른쪽 직진)
#      ┌▶ i 까지 처리하고, 뒤의 A 구간을 건너뛰는 두 방법 비교
#      │    ① 오른쪽 i → 되돌아 뒤쪽 : 2*i + tail
#      │    ② 뒤쪽 먼저 → 되돌아 앞쪽 : i + 2*tail
#      └──
#      ▼
#   [답] 상하 + 좌우

def solution(name):
    # 글자 수
    n = len(name)
    # A 에서 올라가기와 Z 를 거쳐 내려가기 중 적은 횟수
    updown = sum(min(ord(c) - ord("A"), ord("Z") - ord(c) + 1) for c in name)

    # 오른쪽으로만 갈 때의 이동 수
    move = n - 1
    # 되돌아갈 지점 i 를 모두 시도
    for i in range(n):
        # i 바로 다음부터
        nxt = i + 1
        # A 가 이어지면
        while nxt < n and name[nxt] == "A":
            # 건너뛴다
            nxt += 1
        # A 구간 뒤에 남은 글자 수
        tail = n - nxt
        # 세 방법 중 최소 이동
        move = min(move, 2 * i + tail, i + 2 * tail)

    # 총 조작 수
    return updown + move
