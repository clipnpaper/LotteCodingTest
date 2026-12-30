# (solution 인자 튜플, 기대 결과) 목록. 반례를 직접 추가해도 됩니다.
CASES = [
    (([["ICN", "JFK"], ["HND", "IAD"], ["JFK", "HND"]],), ["ICN", "JFK", "HND", "IAD"]),
    (([["ICN", "SFO"], ["ICN", "ATL"], ["SFO", "ATL"], ["ATL", "ICN"], ["ATL", "SFO"]],), ["ICN", "ATL", "ICN", "SFO", "ATL", "SFO"]),
    (([["ICN", "B"], ["ICN", "C"], ["C", "ICN"]],), ["ICN", "C", "ICN", "B"]),
]
