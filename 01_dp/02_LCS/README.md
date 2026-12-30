# LCS

- 출처: [BOJ 9251](https://www.acmicpc.net/problem/9251)
- 분류: Dynamic Programming (동적 계획법)
- 난이도: 백준 골드 5

## 문제 요약

두 문자열의 최장 공통 부분 수열(순서를 유지하며 고른 글자)의 길이를 구합니다.

## 함수 형식

`solution(a, b)`

- `a`, `b`: 대문자 문자열 (1,000자 이하)
- 반환: LCS 길이

## 예시

| 인자 | 결과 |
|---|---|
| `"ACAYKP", "CAPCAK"` | `4` |
| `"ABC", "DEF"` | `0` |

## 채점

```powershell
python check.py 1 2
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

`dp[i][j]` = a 의 앞 i 글자와 b 의 앞 j 글자의 LCS 길이. 끝 글자가 같으면 대각선 +1, 다르면 한쪽 글자를 버린 두 경우 중 큰 값입니다.

- 시간 O(nm)

</details>
