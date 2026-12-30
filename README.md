# 알고리즘 코딩 테스트 연습 (Python)

우선순위 순서대로 `01_dp` 부터 `06_greedy` 까지 풀어 갑니다. 각 분야 안에서도 앞 번호가 먼저입니다.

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

| 번호 | 문제 | 출처 | 완료 |
|---|---|---|---|
| 1 | [1로 만들기](01_dp/01_1로_만들기/README.md) | [BOJ 1463](https://www.acmicpc.net/problem/1463) | ☐ |
| 2 | [1, 2, 3 더하기](01_dp/02_123_더하기/README.md) | [BOJ 9095](https://www.acmicpc.net/problem/9095) | ☐ |
| 3 | [계단 오르기](01_dp/03_계단_오르기/README.md) | [BOJ 2579](https://www.acmicpc.net/problem/2579) | ☐ |
| 4 | [RGB거리](01_dp/04_RGB거리/README.md) | [BOJ 1149](https://www.acmicpc.net/problem/1149) | ☐ |
| 5 | [정수 삼각형](01_dp/05_정수_삼각형/README.md) | [PGS 43105](https://school.programmers.co.kr/learn/courses/30/lessons/43105) | ☐ |
| 6 | [등굣길](01_dp/06_등굣길/README.md) | [PGS 42898](https://school.programmers.co.kr/learn/courses/30/lessons/42898) | ☐ |
| 7 | [N으로 표현](01_dp/07_N으로_표현/README.md) | [PGS 42895](https://school.programmers.co.kr/learn/courses/30/lessons/42895) | ☐ |
| 8 | [도둑질](01_dp/08_도둑질/README.md) | [PGS 42897](https://school.programmers.co.kr/learn/courses/30/lessons/42897) | ☐ |
| 9 | [가장 긴 증가하는 부분 수열](01_dp/09_가장_긴_증가_부분수열/README.md) | [BOJ 11053](https://www.acmicpc.net/problem/11053) | ☐ |
| 10 | [평범한 배낭](01_dp/10_평범한_배낭/README.md) | [BOJ 12865](https://www.acmicpc.net/problem/12865) | ☐ |

### 2. Graph (그래프)

| 번호 | 문제 | 출처 | 완료 |
|---|---|---|---|
| 1 | [가장 먼 노드](02_graph/01_가장_먼_노드/README.md) | [PGS 49189](https://school.programmers.co.kr/learn/courses/30/lessons/49189) | ☐ |
| 2 | [순위](02_graph/02_순위/README.md) | [PGS 49191](https://school.programmers.co.kr/learn/courses/30/lessons/49191) | ☐ |
| 3 | [최단경로](02_graph/03_최단경로/README.md) | [BOJ 1753](https://www.acmicpc.net/problem/1753) | ☐ |
| 4 | [플로이드](02_graph/04_플로이드/README.md) | [BOJ 11404](https://www.acmicpc.net/problem/11404) | ☐ |
| 5 | [최소비용 구하기](02_graph/05_최소비용_구하기/README.md) | [BOJ 1916](https://www.acmicpc.net/problem/1916) | ☐ |
| 6 | [섬 연결하기](02_graph/06_섬_연결하기/README.md) | [PGS 42861](https://school.programmers.co.kr/learn/courses/30/lessons/42861) | ☐ |
| 7 | [ACM Craft](02_graph/07_ACM_Craft/README.md) | [BOJ 1005](https://www.acmicpc.net/problem/1005) | ☐ |
| 8 | [집합의 표현](02_graph/08_집합의_표현/README.md) | [BOJ 1717](https://www.acmicpc.net/problem/1717) | ☐ |
| 9 | [배달](02_graph/09_배달/README.md) | [PGS 12978](https://school.programmers.co.kr/learn/courses/30/lessons/12978) | ☐ |
| 10 | [타임머신](02_graph/10_타임머신/README.md) | [BOJ 11657](https://www.acmicpc.net/problem/11657) | ☐ |

### 3. DFS/BFS (깊이/너비 우선 탐색)

| 번호 | 문제 | 출처 | 완료 |
|---|---|---|---|
| 1 | [타겟 넘버](03_dfs_bfs/01_타겟_넘버/README.md) | [PGS 43165](https://school.programmers.co.kr/learn/courses/30/lessons/43165) | ☐ |
| 2 | [네트워크](03_dfs_bfs/02_네트워크/README.md) | [PGS 43162](https://school.programmers.co.kr/learn/courses/30/lessons/43162) | ☐ |
| 3 | [게임 맵 최단거리](03_dfs_bfs/03_게임_맵_최단거리/README.md) | [PGS 1844](https://school.programmers.co.kr/learn/courses/30/lessons/1844) | ☐ |
| 4 | [단어 변환](03_dfs_bfs/04_단어_변환/README.md) | [PGS 43163](https://school.programmers.co.kr/learn/courses/30/lessons/43163) | ☐ |
| 5 | [여행경로](03_dfs_bfs/05_여행경로/README.md) | [PGS 43164](https://school.programmers.co.kr/learn/courses/30/lessons/43164) | ☐ |
| 6 | [DFS와 BFS](03_dfs_bfs/06_DFS와_BFS/README.md) | [BOJ 1260](https://www.acmicpc.net/problem/1260) | ☐ |
| 7 | [바이러스](03_dfs_bfs/07_바이러스/README.md) | [BOJ 2606](https://www.acmicpc.net/problem/2606) | ☐ |
| 8 | [단지번호붙이기](03_dfs_bfs/08_단지번호붙이기/README.md) | [BOJ 2667](https://www.acmicpc.net/problem/2667) | ☐ |
| 9 | [미로 탐색](03_dfs_bfs/09_미로_탐색/README.md) | [BOJ 2178](https://www.acmicpc.net/problem/2178) | ☐ |
| 10 | [토마토](03_dfs_bfs/10_토마토/README.md) | [BOJ 7576](https://www.acmicpc.net/problem/7576) | ☐ |

### 4. Binary Search (이분 탐색)

| 번호 | 문제 | 출처 | 완료 |
|---|---|---|---|
| 1 | [수 찾기](04_binary_search/01_수_찾기/README.md) | [BOJ 1920](https://www.acmicpc.net/problem/1920) | ☐ |
| 2 | [숫자 카드 2](04_binary_search/02_숫자_카드_2/README.md) | [BOJ 10816](https://www.acmicpc.net/problem/10816) | ☐ |
| 3 | [랜선 자르기](04_binary_search/03_랜선_자르기/README.md) | [BOJ 1654](https://www.acmicpc.net/problem/1654) | ☐ |
| 4 | [나무 자르기](04_binary_search/04_나무_자르기/README.md) | [BOJ 2805](https://www.acmicpc.net/problem/2805) | ☐ |
| 5 | [입국심사](04_binary_search/05_입국심사/README.md) | [PGS 43238](https://school.programmers.co.kr/learn/courses/30/lessons/43238) | ☐ |
| 6 | [징검다리 건너기](04_binary_search/06_징검다리_건너기/README.md) | [PGS 64062](https://school.programmers.co.kr/learn/courses/30/lessons/64062) | ☐ |
| 7 | [공유기 설치](04_binary_search/07_공유기_설치/README.md) | [BOJ 2110](https://www.acmicpc.net/problem/2110) | ☐ |
| 8 | [징검다리](04_binary_search/08_징검다리/README.md) | [PGS 43236](https://school.programmers.co.kr/learn/courses/30/lessons/43236) | ☐ |
| 9 | [K번째 수](04_binary_search/09_K번째_수/README.md) | [BOJ 1300](https://www.acmicpc.net/problem/1300) | ☐ |
| 10 | [가장 긴 증가하는 부분 수열 2](04_binary_search/10_가장_긴_증가_부분수열_2/README.md) | [BOJ 12015](https://www.acmicpc.net/problem/12015) | ☐ |

### 5. Data Structure (스택, 큐, 해시, 힙)

| 번호 | 문제 | 출처 | 완료 |
|---|---|---|---|
| 1 | [같은 숫자는 싫어](05_data_structure/01_같은_숫자는_싫어/README.md) | [PGS 12906](https://school.programmers.co.kr/learn/courses/30/lessons/12906) | ☐ |
| 2 | [올바른 괄호](05_data_structure/02_올바른_괄호/README.md) | [PGS 12909](https://school.programmers.co.kr/learn/courses/30/lessons/12909) | ☐ |
| 3 | [기능개발](05_data_structure/03_기능개발/README.md) | [PGS 42586](https://school.programmers.co.kr/learn/courses/30/lessons/42586) | ☐ |
| 4 | [프로세스](05_data_structure/04_프로세스/README.md) | [PGS 42587](https://school.programmers.co.kr/learn/courses/30/lessons/42587) | ☐ |
| 5 | [완주하지 못한 선수](05_data_structure/05_완주하지_못한_선수/README.md) | [PGS 42576](https://school.programmers.co.kr/learn/courses/30/lessons/42576) | ☐ |
| 6 | [의상](05_data_structure/06_의상/README.md) | [PGS 42578](https://school.programmers.co.kr/learn/courses/30/lessons/42578) | ☐ |
| 7 | [더 맵게](05_data_structure/07_더_맵게/README.md) | [PGS 42626](https://school.programmers.co.kr/learn/courses/30/lessons/42626) | ☐ |
| 8 | [주식가격](05_data_structure/08_주식가격/README.md) | [PGS 42584](https://school.programmers.co.kr/learn/courses/30/lessons/42584) | ☐ |
| 9 | [최소 힙](05_data_structure/09_최소_힙/README.md) | [BOJ 1927](https://www.acmicpc.net/problem/1927) | ☐ |
| 10 | [오큰수](05_data_structure/10_오큰수/README.md) | [BOJ 17298](https://www.acmicpc.net/problem/17298) | ☐ |

### 6. Greedy (그리디)

| 번호 | 문제 | 출처 | 완료 |
|---|---|---|---|
| 1 | [체육복](06_greedy/01_체육복/README.md) | [PGS 42862](https://school.programmers.co.kr/learn/courses/30/lessons/42862) | ☐ |
| 2 | [큰 수 만들기](06_greedy/02_큰_수_만들기/README.md) | [PGS 42883](https://school.programmers.co.kr/learn/courses/30/lessons/42883) | ☐ |
| 3 | [구명보트](06_greedy/03_구명보트/README.md) | [PGS 42885](https://school.programmers.co.kr/learn/courses/30/lessons/42885) | ☐ |
| 4 | [조이스틱](06_greedy/04_조이스틱/README.md) | [PGS 42860](https://school.programmers.co.kr/learn/courses/30/lessons/42860) | ☐ |
| 5 | [단속카메라](06_greedy/05_단속카메라/README.md) | [PGS 42884](https://school.programmers.co.kr/learn/courses/30/lessons/42884) | ☐ |
| 6 | [동전 0](06_greedy/06_동전_0/README.md) | [BOJ 11047](https://www.acmicpc.net/problem/11047) | ☐ |
| 7 | [회의실 배정](06_greedy/07_회의실_배정/README.md) | [BOJ 1931](https://www.acmicpc.net/problem/1931) | ☐ |
| 8 | [ATM](06_greedy/08_ATM/README.md) | [BOJ 11399](https://www.acmicpc.net/problem/11399) | ☐ |
| 9 | [잃어버린 괄호](06_greedy/09_잃어버린_괄호/README.md) | [BOJ 1541](https://www.acmicpc.net/problem/1541) | ☐ |
| 10 | [주유소](06_greedy/10_주유소/README.md) | [BOJ 13305](https://www.acmicpc.net/problem/13305) | ☐ |
