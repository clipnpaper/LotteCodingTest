# 단어 변환

- 출처: [PGS 43163](https://school.programmers.co.kr/learn/courses/30/lessons/43163)
- 분류: DFS/BFS (깊이/너비 우선 탐색)
- 난이도: 프로그래머스 Lv.3

## 문제 요약

begin 단어를 한 번에 한 글자씩 바꿔 target 으로 만듭니다. 중간 단어는 words 안에 있어야 합니다. 최소 변환 횟수를 구합니다.

## 함수 형식

`solution(begin, target, words)`

- `begin`, `target`: 단어, `words`: 사용 가능한 단어 목록
- 반환: 최소 횟수, 불가능하면 0

## 예시

| 인자 | 결과 |
|---|---|
| `"hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]` | `4` |
| `"hit", "cog", ["hot", "dot", "dog", "lot", "log"]` | `0` |

## 채점

```powershell
python check.py 3 4
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

단어를 노드, "한 글자 차이"를 간선으로 보면 최단 거리 BFS 입니다.

- 시간 O(N²·L)

</details>
