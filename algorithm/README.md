# 알고리즘 코딩 테스트 연습 (Python)

난이도 범위는 프로그래머스 Lv.2~4, 백준 실버 2~플래티넘 4 입니다.

우선순위 순서대로 `01_dp` 부터 `06_greedy` 까지 풀어 갑니다. 각 분야 안에서는 목록의 난이도를 보고 낮은 것부터 고르면 됩니다.

## 문제 폴더 구성

| 파일 | 용도 |
|---|---|
| `README.md` | 문제 요약, 함수 형식, 해설(접힘) |
| `exam.py` | 출발 함수만 있는 파일. 처음부터 직접 풀기 |
| `exam_skeleton.py` | 핵심 부분이 `__1__` 빈칸이고 `TODO` 힌트가 있는 파일 |
| `exam_solution.py` | 주석이 달린 정답 코드 |
| `cases.py` | 채점에 쓰는 입력과 기대 결과 |

추천 순서: `exam.py` 로 시도 → 막히면 `exam_skeleton.py` → 마지막에 `exam_solution.py` 확인.

## 채점 방법

이 폴더에서 실행합니다. 추가 패키지는 필요 없습니다.

```powershell
python check.py 1 3
```

`1 3` 은 1번 분야(DP)의 3번 문제라는 뜻입니다.

| 명령 | 채점 대상 |
|---|---|
| `python check.py 1 3` | `exam.py` |
| `python check.py 1 3 -s` | `exam_skeleton.py` |
| `python check.py 1 3 -a` | `exam_solution.py` |
| `python check.py 1` | 1번 분야 전체의 `exam.py` |
| `python check.py` | 전체 문제의 `exam.py` 진행 현황 |

## 알아 둘 점

- 백준 문제는 원래 표준 입출력 방식이지만, 여기서는 모두 `def solution(...)` 형태로 바꿨습니다. 백준에 제출할 때는 `input()` 으로 읽어 `solution` 을 호출하고 `print` 하면 됩니다.
- 문제 설명은 원문을 옮기지 않고 요약했습니다. 정확한 제한 조건은 출처 링크에서 확인하세요.
- `cases.py` 는 예제 수준의 검사입니다. 통과해도 시간 초과나 반례가 있을 수 있으니 원래 사이트에 제출해 확인하세요.

## 문제 목록

### 1. Dynamic Programming (동적 계획법)

| 번호 | 문제 | 출처 | 난이도 | 완료 |
|---|---|---|---|---|
| 1 | [포도주 시식](01_dp/01_포도주_시식/README.md) | [BOJ 2156](https://www.acmicpc.net/problem/2156) | 백준 실버 1 | ☐ |
| 2 | [LCS](01_dp/02_LCS/README.md) | [BOJ 9251](https://www.acmicpc.net/problem/9251) | 백준 골드 5 | ☐ |
| 3 | [행렬 곱셈 순서](01_dp/03_행렬_곱셈_순서/README.md) | [BOJ 11049](https://www.acmicpc.net/problem/11049) | 백준 골드 3 | ☐ |
| 4 | [RGB거리](01_dp/04_RGB거리/README.md) | [BOJ 1149](https://www.acmicpc.net/problem/1149) | 백준 실버 1 | ☐ |
| 5 | [정수 삼각형](01_dp/05_정수_삼각형/README.md) | [PGS 43105](https://school.programmers.co.kr/learn/courses/30/lessons/43105) | 프로그래머스 Lv.3 | ☐ |
| 6 | [등굣길](01_dp/06_등굣길/README.md) | [PGS 42898](https://school.programmers.co.kr/learn/courses/30/lessons/42898) | 프로그래머스 Lv.3 | ☐ |
| 7 | [N으로 표현](01_dp/07_N으로_표현/README.md) | [PGS 42895](https://school.programmers.co.kr/learn/courses/30/lessons/42895) | 프로그래머스 Lv.3 | ☐ |
| 8 | [도둑질](01_dp/08_도둑질/README.md) | [PGS 42897](https://school.programmers.co.kr/learn/courses/30/lessons/42897) | 프로그래머스 Lv.4 | ☐ |
| 9 | [가장 긴 증가하는 부분 수열](01_dp/09_가장_긴_증가_부분수열/README.md) | [BOJ 11053](https://www.acmicpc.net/problem/11053) | 백준 실버 2 | ☐ |
| 10 | [평범한 배낭](01_dp/10_평범한_배낭/README.md) | [BOJ 12865](https://www.acmicpc.net/problem/12865) | 백준 골드 5 | ☐ |

### 2. Graph (그래프)

| 번호 | 문제 | 출처 | 난이도 | 완료 |
|---|---|---|---|---|
| 1 | [가장 먼 노드](02_graph/01_가장_먼_노드/README.md) | [PGS 49189](https://school.programmers.co.kr/learn/courses/30/lessons/49189) | 프로그래머스 Lv.3 | ☐ |
| 2 | [순위](02_graph/02_순위/README.md) | [PGS 49191](https://school.programmers.co.kr/learn/courses/30/lessons/49191) | 프로그래머스 Lv.3 | ☐ |
| 3 | [최단경로](02_graph/03_최단경로/README.md) | [BOJ 1753](https://www.acmicpc.net/problem/1753) | 백준 골드 4 | ☐ |
| 4 | [플로이드](02_graph/04_플로이드/README.md) | [BOJ 11404](https://www.acmicpc.net/problem/11404) | 백준 골드 4 | ☐ |
| 5 | [최소비용 구하기](02_graph/05_최소비용_구하기/README.md) | [BOJ 1916](https://www.acmicpc.net/problem/1916) | 백준 골드 5 | ☐ |
| 6 | [섬 연결하기](02_graph/06_섬_연결하기/README.md) | [PGS 42861](https://school.programmers.co.kr/learn/courses/30/lessons/42861) | 프로그래머스 Lv.3 | ☐ |
| 7 | [ACM Craft](02_graph/07_ACM_Craft/README.md) | [BOJ 1005](https://www.acmicpc.net/problem/1005) | 백준 골드 3 | ☐ |
| 8 | [집합의 표현](02_graph/08_집합의_표현/README.md) | [BOJ 1717](https://www.acmicpc.net/problem/1717) | 백준 골드 5 | ☐ |
| 9 | [배달](02_graph/09_배달/README.md) | [PGS 12978](https://school.programmers.co.kr/learn/courses/30/lessons/12978) | 프로그래머스 Lv.2 | ☐ |
| 10 | [타임머신](02_graph/10_타임머신/README.md) | [BOJ 11657](https://www.acmicpc.net/problem/11657) | 백준 골드 4 | ☐ |
| 11 | [K번째 최단경로 찾기](02_graph/11_K번째_최단경로/README.md) | [BOJ 1854](https://www.acmicpc.net/problem/1854) | 백준 플래티넘 4 | ☐ |

### 3. DFS/BFS (깊이/너비 우선 탐색)

| 번호 | 문제 | 출처 | 난이도 | 완료 |
|---|---|---|---|---|
| 1 | [타겟 넘버](03_dfs_bfs/01_타겟_넘버/README.md) | [PGS 43165](https://school.programmers.co.kr/learn/courses/30/lessons/43165) | 프로그래머스 Lv.2 | ☐ |
| 2 | [네트워크](03_dfs_bfs/02_네트워크/README.md) | [PGS 43162](https://school.programmers.co.kr/learn/courses/30/lessons/43162) | 프로그래머스 Lv.3 | ☐ |
| 3 | [게임 맵 최단거리](03_dfs_bfs/03_게임_맵_최단거리/README.md) | [PGS 1844](https://school.programmers.co.kr/learn/courses/30/lessons/1844) | 프로그래머스 Lv.2 | ☐ |
| 4 | [단어 변환](03_dfs_bfs/04_단어_변환/README.md) | [PGS 43163](https://school.programmers.co.kr/learn/courses/30/lessons/43163) | 프로그래머스 Lv.3 | ☐ |
| 5 | [여행경로](03_dfs_bfs/05_여행경로/README.md) | [PGS 43164](https://school.programmers.co.kr/learn/courses/30/lessons/43164) | 프로그래머스 Lv.3 | ☐ |
| 6 | [DFS와 BFS](03_dfs_bfs/06_DFS와_BFS/README.md) | [BOJ 1260](https://www.acmicpc.net/problem/1260) | 백준 실버 2 | ☐ |
| 7 | [벽 부수고 이동하기](03_dfs_bfs/07_벽_부수고_이동하기/README.md) | [BOJ 2206](https://www.acmicpc.net/problem/2206) | 백준 골드 3 | ☐ |
| 8 | [단지번호붙이기](03_dfs_bfs/08_단지번호붙이기/README.md) | [BOJ 2667](https://www.acmicpc.net/problem/2667) | 백준 실버 1 | ☐ |
| 9 | [미로 탐색](03_dfs_bfs/09_미로_탐색/README.md) | [BOJ 2178](https://www.acmicpc.net/problem/2178) | 백준 실버 1 | ☐ |
| 10 | [토마토](03_dfs_bfs/10_토마토/README.md) | [BOJ 7576](https://www.acmicpc.net/problem/7576) | 백준 골드 5 | ☐ |

### 4. Binary Search (이분 탐색)

| 번호 | 문제 | 출처 | 난이도 | 완료 |
|---|---|---|---|---|
| 1 | [기타 레슨](04_binary_search/01_기타_레슨/README.md) | [BOJ 2343](https://www.acmicpc.net/problem/2343) | 백준 실버 1 | ☐ |
| 2 | [용액](04_binary_search/02_용액/README.md) | [BOJ 2467](https://www.acmicpc.net/problem/2467) | 백준 골드 5 | ☐ |
| 3 | [랜선 자르기](04_binary_search/03_랜선_자르기/README.md) | [BOJ 1654](https://www.acmicpc.net/problem/1654) | 백준 실버 2 | ☐ |
| 4 | [나무 자르기](04_binary_search/04_나무_자르기/README.md) | [BOJ 2805](https://www.acmicpc.net/problem/2805) | 백준 실버 2 | ☐ |
| 5 | [입국심사](04_binary_search/05_입국심사/README.md) | [PGS 43238](https://school.programmers.co.kr/learn/courses/30/lessons/43238) | 프로그래머스 Lv.3 | ☐ |
| 6 | [징검다리 건너기](04_binary_search/06_징검다리_건너기/README.md) | [PGS 64062](https://school.programmers.co.kr/learn/courses/30/lessons/64062) | 프로그래머스 Lv.3 | ☐ |
| 7 | [공유기 설치](04_binary_search/07_공유기_설치/README.md) | [BOJ 2110](https://www.acmicpc.net/problem/2110) | 백준 골드 4 | ☐ |
| 8 | [징검다리](04_binary_search/08_징검다리/README.md) | [PGS 43236](https://school.programmers.co.kr/learn/courses/30/lessons/43236) | 프로그래머스 Lv.4 | ☐ |
| 9 | [K번째 수](04_binary_search/09_K번째_수/README.md) | [BOJ 1300](https://www.acmicpc.net/problem/1300) | 백준 골드 1 | ☐ |
| 10 | [가장 긴 증가하는 부분 수열 2](04_binary_search/10_가장_긴_증가_부분수열_2/README.md) | [BOJ 12015](https://www.acmicpc.net/problem/12015) | 백준 골드 2 | ☐ |

### 5. Data Structure (스택, 큐, 해시, 힙)

| 번호 | 문제 | 출처 | 난이도 | 완료 |
|---|---|---|---|---|
| 1 | [전화번호 목록](05_data_structure/01_전화번호_목록/README.md) | [PGS 42577](https://school.programmers.co.kr/learn/courses/30/lessons/42577) | 프로그래머스 Lv.2 | ☐ |
| 2 | [올바른 괄호](05_data_structure/02_올바른_괄호/README.md) | [PGS 12909](https://school.programmers.co.kr/learn/courses/30/lessons/12909) | 프로그래머스 Lv.2 | ☐ |
| 3 | [기능개발](05_data_structure/03_기능개발/README.md) | [PGS 42586](https://school.programmers.co.kr/learn/courses/30/lessons/42586) | 프로그래머스 Lv.2 | ☐ |
| 4 | [프로세스](05_data_structure/04_프로세스/README.md) | [PGS 42587](https://school.programmers.co.kr/learn/courses/30/lessons/42587) | 프로그래머스 Lv.2 | ☐ |
| 5 | [이중우선순위큐](05_data_structure/05_이중우선순위큐/README.md) | [PGS 42628](https://school.programmers.co.kr/learn/courses/30/lessons/42628) | 프로그래머스 Lv.3 | ☐ |
| 6 | [의상](05_data_structure/06_의상/README.md) | [PGS 42578](https://school.programmers.co.kr/learn/courses/30/lessons/42578) | 프로그래머스 Lv.2 | ☐ |
| 7 | [더 맵게](05_data_structure/07_더_맵게/README.md) | [PGS 42626](https://school.programmers.co.kr/learn/courses/30/lessons/42626) | 프로그래머스 Lv.2 | ☐ |
| 8 | [주식가격](05_data_structure/08_주식가격/README.md) | [PGS 42584](https://school.programmers.co.kr/learn/courses/30/lessons/42584) | 프로그래머스 Lv.2 | ☐ |
| 9 | [최소 힙](05_data_structure/09_최소_힙/README.md) | [BOJ 1927](https://www.acmicpc.net/problem/1927) | 백준 실버 2 | ☐ |
| 10 | [오큰수](05_data_structure/10_오큰수/README.md) | [BOJ 17298](https://www.acmicpc.net/problem/17298) | 백준 골드 4 | ☐ |

### 6. Greedy (그리디)

| 번호 | 문제 | 출처 | 난이도 | 완료 |
|---|---|---|---|---|
| 1 | [카드 정렬하기](06_greedy/01_카드_정렬하기/README.md) | [BOJ 1715](https://www.acmicpc.net/problem/1715) | 백준 골드 4 | ☐ |
| 2 | [큰 수 만들기](06_greedy/02_큰_수_만들기/README.md) | [PGS 42883](https://school.programmers.co.kr/learn/courses/30/lessons/42883) | 프로그래머스 Lv.2 | ☐ |
| 3 | [구명보트](06_greedy/03_구명보트/README.md) | [PGS 42885](https://school.programmers.co.kr/learn/courses/30/lessons/42885) | 프로그래머스 Lv.2 | ☐ |
| 4 | [조이스틱](06_greedy/04_조이스틱/README.md) | [PGS 42860](https://school.programmers.co.kr/learn/courses/30/lessons/42860) | 프로그래머스 Lv.2 | ☐ |
| 5 | [단속카메라](06_greedy/05_단속카메라/README.md) | [PGS 42884](https://school.programmers.co.kr/learn/courses/30/lessons/42884) | 프로그래머스 Lv.3 | ☐ |
| 6 | [보석 도둑](06_greedy/06_보석_도둑/README.md) | [BOJ 1202](https://www.acmicpc.net/problem/1202) | 백준 골드 2 | ☐ |
| 7 | [회의실 배정](06_greedy/07_회의실_배정/README.md) | [BOJ 1931](https://www.acmicpc.net/problem/1931) | 백준 골드 5 | ☐ |
| 8 | [수 묶기](06_greedy/08_수_묶기/README.md) | [BOJ 1744](https://www.acmicpc.net/problem/1744) | 백준 골드 4 | ☐ |
| 9 | [잃어버린 괄호](06_greedy/09_잃어버린_괄호/README.md) | [BOJ 1541](https://www.acmicpc.net/problem/1541) | 백준 실버 2 | ☐ |
| 10 | [센서](06_greedy/10_센서/README.md) | [BOJ 2212](https://www.acmicpc.net/problem/2212) | 백준 골드 5 | ☐ |
