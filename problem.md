# Modular Subsequence GCD

You are given an array `a` of `n` positive integers and a positive integer `m`.
Find the maximum possible GCD of any non-empty subsequence of `a` such that the sum of the subsequence is divisible by `m`.

## Input
- First line: `n` and `m` (1 ≤ n ≤ 1000, 1 ≤ m ≤ 100).
- Second line: `n` integers `a_1, a_2, ..., a_n` (1 ≤ a_i ≤ 10^5).

## Output
Print a single integer — the maximum GCD described above.

## Examples
Input:
4 3
6 9 12 15
Output:
3

Input:
3 5
10 20 30
Output:
10

Input:
2 4
2 6
Output:
2

## Note
It is guaranteed that at least one non-empty subsequence of `a` has a sum divisible by `m`.