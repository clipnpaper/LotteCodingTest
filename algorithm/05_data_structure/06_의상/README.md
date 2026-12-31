# 의상

- 출처: [PGS 42578](https://school.programmers.co.kr/learn/courses/30/lessons/42578)
- 분류: Data Structure (스택, 큐, 해시, 힙)
- 난이도: 프로그래머스 Lv.2

## 문제 요약

종류별로 최대 하나씩 입고, 최소 하나는 입어야 할 때 서로 다른 옷 조합의 수를 구합니다.

## 함수 형식

`solution(clothes)`

- `clothes`: `[[이름, 종류], ...]`
- 반환: 조합 수

## 예시

| 인자 | 결과 |
|---|---|
| `[["yellow_hat", "headgear"], ["blue_sunglasses", "eyewear"], ["green_turban", "headgear"]]` | `5` |
| `[["crow_mask", "face"], ["blue_mask", "face"], ["smoky", "face"]]` | `3` |

## 채점

```powershell
python check.py 5 6
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

종류별 개수가 c 면 "안 입기"까지 c+1 가지입니다. 모두 곱한 뒤 "아무것도 안 입기" 1가지를 뺍니다.

- 시간 O(n)

</details>
