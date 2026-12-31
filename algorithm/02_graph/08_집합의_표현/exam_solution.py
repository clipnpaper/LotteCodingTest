# =====================================================================
#  [BOJ 1717] 집합의 표현 - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/1717
# =====================================================================

# [흐름도]
#   [준비] 원소 0..n 이 각자 대표
#      ▼
#   ┌▶ 연산 (t, a, b)
#   │   ra = find(a), rb = find(b)
#   │   ◇ t == 0 ? ── 예 ─▶ 두 대표를 연결 (합치기)
#   │        └ 아니오 ─▶ ra == rb 면 YES, 아니면 NO
#   └──── 다음 연산
#      ▼
#   [답] answer

def solution(n, ops):
    # 처음에는 모두 서로 다른 집합
    parent = list(range(n + 1))

    # x 가 속한 집합의 대표 찾기
    def find(x):
        # 대표에 도달할 때까지
        while parent[x] != x:
            # 경로 압축: 다음 탐색이 빨라진다
            parent[x] = parent[parent[x]]
            # 위로 이동
            x = parent[x]
        # 대표
        return x

    # 질의 결과를 모은다
    answer = []
    # 연산을 순서대로 처리
    for t, a, b in ops:
        # 두 원소의 대표를 구한다
        ra, rb = find(a), find(b)
        # 합치기 연산
        if t == 0:
            # a 쪽 대표를 b 쪽 대표 아래에 둔다
            parent[ra] = rb
        else:
            # 대표가 같으면 같은 집합
            answer.append("YES" if ra == rb else "NO")
    # 질의 결과
    return answer
