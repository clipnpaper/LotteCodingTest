# 여행경로

- 출처: [PGS 43164](https://school.programmers.co.kr/learn/courses/30/lessons/43164)
- 분류: DFS/BFS (깊이/너비 우선 탐색)
- 난이도: 프로그래머스 Lv.3

## 문제 요약

주어진 항공권을 모두 한 번씩 사용해 "ICN" 에서 출발하는 경로를 만듭니다. 여러 개면 알파벳 순으로 앞서는 경로를 반환합니다.

## 함수 형식

`solution(tickets)`

- `tickets`: `[[출발, 도착], ...]`
- 반환: 방문 공항 순서 리스트

## 예시

| 인자 | 결과 |
|---|---|
| `[["ICN", "JFK"], ["HND", "IAD"], ["JFK", "HND"]]` | `["ICN", "JFK", "HND", "IAD"]` |
| `[["ICN", "SFO"], ["ICN", "ATL"], ["SFO", "ATL"], ["ATL", "ICN"], ["ATL", "SFO"]]` | `["ICN", "ATL", "ICN", "SFO", "ATL", "SFO"]` |

## 채점

```powershell
python check.py 3 5
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

항공권(간선)을 모두 쓰는 DFS + 백트래킹입니다. 티켓을 정렬해 두면 처음 완성한 경로가 곧 사전순 최소입니다. 막다른 길이면 사용 표시를 되돌립니다.

- 최악 O(n!) 이지만 제한이 작고 조기 종료합니다.

</details>
