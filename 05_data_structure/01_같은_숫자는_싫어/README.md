# 같은 숫자는 싫어

- 출처: [PGS 12906](https://school.programmers.co.kr/learn/courses/30/lessons/12906)
- 분류: Data Structure (스택, 큐, 해시, 힙)

## 문제 요약

배열에서 연속으로 반복되는 숫자는 하나만 남기고 순서를 유지해 반환합니다.

## 함수 형식

`solution(arr)`

- `arr`: 0~9 정수 리스트
- 반환: 연속 중복을 제거한 리스트

## 예시

| 인자 | 결과 |
|---|---|
| `[1, 1, 3, 3, 0, 1, 1]` | `[1, 3, 0, 1]` |
| `[4, 4, 4, 3, 3]` | `[4, 3]` |

## 채점

```powershell
python check.py 5 1
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

결과를 스택처럼 쓰며, 맨 위 값과 다를 때만 넣습니다.

- 시간 O(n)

</details>
