# =====================================================================
#  [PGS 42861] 섬 연결하기 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/42861
# =====================================================================

# [흐름도]
#   [준비] 각 섬이 자기 자신의 대표
#      ▼
#   [정렬] 다리를 비용 오름차순
#      ▼
#   ┌▶ 다리 (a, b, cost)
#   │   ◇ a 의 대표 != b 의 대표 ?
#   │      ├─ 예   : 두 그룹 합치고 cost 더하기
#   │      └─ 아니오: 사이클이므로 버림
#   └──── 다음 다리
#      ▼
#   [답] total

def solution(n, costs):
    # parent[x] : x 가 가리키는 부모. 처음엔 자기 자신
    parent = list(range(n))

    # x 가 속한 그룹의 대표를 찾는다
    def find(x):
        # 부모가 자기 자신이면 대표
        while parent[x] != x:
            # 부모를 조부모로 바꿔 경로를 짧게 만든다
            parent[x] = parent[parent[x]]
            # 한 단계 위로
            x = parent[x]
        # 대표 번호
        return x

    # 선택한 다리 비용의 합
    total = 0
    # 싼 다리부터 하나씩
    for a, b, cost in sorted(costs, key=lambda e: e[2]):
        # 양쪽 섬의 대표
        ra, rb = find(a), find(b)
        # 아직 연결되지 않은 그룹이라면
        if ra != rb:
            # b 쪽 그룹을 a 쪽 아래에 붙인다
            parent[rb] = ra
            # 이 다리를 건설
            total += cost
    # 모두 연결하는 최소 비용
    return total
