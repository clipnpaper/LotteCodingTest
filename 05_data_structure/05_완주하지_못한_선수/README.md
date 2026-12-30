# 완주하지 못한 선수

- 출처: [PGS 42576](https://school.programmers.co.kr/learn/courses/30/lessons/42576)
- 분류: Data Structure (스택, 큐, 해시, 힙)

## 문제 요약

참가자 명단과 완주자 명단에서 완주하지 못한 한 명을 찾습니다. 동명이인이 있을 수 있습니다.

## 함수 형식

`solution(participant, completion)`

- `participant`, `completion`: 이름 리스트
- 반환: 완주하지 못한 선수 이름

## 예시

| 인자 | 결과 |
|---|---|
| `["leo", "kiki", "eden"], ["eden", "kiki"]` | `"leo"` |
| `["mislav", "stanko", "mislav", "ana"], ["stanko", "ana", "mislav"]` | `"mislav"` |

## 채점

```powershell
python check.py 5 5
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

해시(`Counter`)로 이름별 인원을 세고 빼면 한 명만 남습니다. `set` 은 동명이인을 처리하지 못합니다.

- 시간 O(n)

</details>
