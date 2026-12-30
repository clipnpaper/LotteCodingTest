# 타겟 넘버

- 출처: [PGS 43165](https://school.programmers.co.kr/learn/courses/30/lessons/43165)
- 분류: DFS/BFS (깊이/너비 우선 탐색)
- 난이도: 프로그래머스 Lv.2

## 문제 요약

숫자들의 순서를 바꾸지 않고 각각 더하거나 빼서 target 을 만드는 방법의 수를 구합니다.

## 함수 형식

`solution(numbers, target)`

- `numbers`: 길이 2~20 의 자연수 리스트, `target`
- 반환: 방법의 수

## 예시

| 인자 | 결과 |
|---|---|
| `[1, 1, 1, 1, 1], 3` | `5` |
| `[4, 1, 2, 1], 4` | `2` |

## 채점

```powershell
python check.py 3 1
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

각 숫자마다 +, - 두 갈래로 뻗는 DFS 입니다. 끝까지 사용했을 때 합이 target 이면 1 을 셉니다.

- 시간 O(2^n)

</details>
