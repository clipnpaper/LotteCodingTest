# 네트워크

- 출처: [PGS 43162](https://school.programmers.co.kr/learn/courses/30/lessons/43162)
- 분류: DFS/BFS (깊이/너비 우선 탐색)

## 문제 요약

컴퓨터 연결 정보가 인접 행렬로 주어질 때 네트워크(연결 요소)의 개수를 구합니다.

## 함수 형식

`solution(n, computers)`

- `n`: 컴퓨터 수, `computers`: n×n 인접 행렬
- 반환: 네트워크 수

## 예시

| 인자 | 결과 |
|---|---|
| `3, [[1, 1, 0], [1, 1, 0], [0, 0, 1]]` | `2` |
| `3, [[1, 1, 0], [1, 1, 1], [0, 1, 1]]` | `1` |

## 채점

```powershell
python check.py 3 2
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

방문하지 않은 컴퓨터에서 DFS 를 시작할 때마다 네트워크가 하나 늘어납니다.

- 시간 O(n²)

</details>
