# DSA Progress Tracker

Source: Must-do_Learning_Path.xlsx (150 problems, M0-M18). Language: Python.
Status: Not started / Solving / Revise / Done.

## Section 1: M0 Recursion Warm-up
| # | Problem | Status | Solution |
|---|---|---|---|
| 1 | Print numbers 1 -> N | Revise (print-after-call answered; swap in Version B and N=5000 options still open) | M0/01_print_1_to_n.py |
| 2 | Sum of first N natural numbers | Revise (open: Q13, 6c, 14, 17, tail-rec) | M0/02_sum_n.py |
| 3 | Factorial | Done | M0/03_factorial.py |
| 4 | Reverse String | Done (revise comparison direction) | M0/04_reverse_string.py |
| 5 | Palindrome check (recursive) | Done (revise Q44 no-return, comparison counting) | M0/05_palindrome.py |

## Section 2: M1 Backtracking
| # | Problem | Status | Solution |
|---|---|---|---|
| 6 | Generate all subsequences of a string | Revise (recursion version passes all tests; Q12-Q15 open) | M1/01_subsequences.py |
| 7 | Subsets | Done (revise copy + pop/backtrack) | M1/02_subsets.py |
| 8 | Subsets II | Done (independent set-based solution tested; revise duplicate skipping) | temp/subsets2.py |
| 9 | Letter Combinations of a Phone Number | Done (all 8 tests + exhaustive check pass; revise empty-input guard) | M1/04_letter_combinations.py |
| 10 | Combinations | Done (all 10 tests pass; revise start index i vs num+1, dry run first) | M1/05_combinations.py |

## Struggle log (used for revision)
Each entry: problem, where I struggled, and the question to ask me at revision time.

### P1 Print 1 -> N
- **Print before vs after the recursive call.** (Answered later in P2 session: after-call prints 1 2 3.) Earlier never answered the order experiment, even after 3 prompts. Revision Q: "Print before the call gives what for N=3? After the call? Why?"
- **Swap lines in Version B** (recursive call before print). Gave a correct description of Version B but did not answer the swap. Revision Q: "What does recursion_up(1,3) print if the call comes before the print?"
- **Recursion limit.** Said 1001; it is 1000 by default. Open: what does recursion(5000) do, and can the limit be changed (sys.setrecursionlimit)? Revision Q: "What happens at N=5000 in Python and what are your options?"
- **Stack frames vs "returning the space".** Terminology slip: returning pops frames. Revision Q: "Explain calling phase vs returning phase using the call stack."
- **N <= 0 output.** Said "return 0". It prints nothing; the function just returns. Revision Q: "What does the function output for N=-5?"
- **Habit:** I tend to skip questions that were asked. Answer each numbered question.
- **Habit (P10):** Dry-run before running, especially when skipping Steps 1-5 for a 'similar' problem. Trace one small input (loop range, path, result at each level).

### P2 Sum of first N
- **Recursion limit again (said 1001 in P1 and P2; 10,000 once).** Limit is 1000 (now solid); function name sys.setrecursionlimit told twice, user said "don't know" - re-ask at revision. Error named "memory full"; it is RecursionError. Revision Q: "Default limit, error name, and which function raises it?"
- **Tail recursion labels swapped (3 asks, still unresolved).** Describes "compute backwards on return" correctly but names it tail recursion; that is NON-tail. Rule: tail = recursive call is the last thing, nothing attached to it. Revision Q: "Which of the two versions is tail recursive and why?"
- **Base case direction.** Proposed `n >= 0` to fix `n == 0`; correct is `n <= 0`. Revision Q: "What does f(3) return with base case n >= 0?"
- **Open, never answered:** O(1) formula n(n+1)/2 (Q13); setrecursionlimit (6c); print-order from P1 (Q14).
- Strength: designed both versions (parameter vs return) on own, dropped the extra `count` parameter.

- **P3 prep: 0! = 0 mistake** (fixed; wrote fact and fact_tail correctly afterwards, applied tail rule). Said 1! = 1 x 0 = 0. Identity for product is 1 (sum base 0, product base 1). Revision Q: "What does factorial base case return and why not 0?"

### P4 Reverse String
- **Comparison direction slips again.** Wrote base case `L <= R` (reversed), then fixed to `L >= R`. Loop condition `L <= R` works but is the flipped form of the base case. Same family as P2 `n >= 0`. Revision Q: "Recursion stops when ___; loop continues while ___."
- **Copied 'List after' column without updating** after swap in trace table. Revision Q: "Trace [a,b,c,d] showing the list after each swap."
- **Indentation slip** on swap line.
- Q24 (in place), Q37 and Q38 answered correctly at the end.
- Strength: found the two-pointer idea alone, swap `a, b = b, a`, empty-list trace, O(n) time/space correct.

### P5 Palindrome
- **Missing `return` on recursive call.** Described the stack behaviour well but missed the result is discarded. First answer to Q44 was "True"; correct is None (second try). Only palindromes hit the bug; mismatches still return False. Revision Q: "What does is_pal('madam') give if the recursive line has no return?"
- **Counting comparisons.** Said 'abca' takes 1 comparison; it is 2 (a/a matches, then b/c fails). A match still counts. Revision Q: "How many comparisons for 'abca', and why not 1?"
- **Return value at mismatch** not stated at first (said "not a palindrome", not `False`). Skipped Q41 once before answering.
- Strengths: got `L >= R` stop condition right (previous slips were this family), code correct first try, 'aca' as 1-comparison example. Tests lacked edge cases until prompted.

### P6 Generate all subsequences
- **Subsequence vs substring.** First said subsequence "has any order"; correct: relative order kept, gaps allowed. Substring = contiguous. Revision Q: "Is 'ac' / 'ba' a substring or subsequence of 'abc'?"
- **Counting.** Answered 26 for n=5 (correct 32 = 2^n). Got 16 and 32 after prompting. Revision Q: "Why does each new character double the count?" (answered: skip or keep).
- **Building the table.** First grouped by first character instead of 'list so far'; row b missed "", row c was split into pieces. Fixed on third try. Revision Q: "Build the list after a, b, c using the doubling rule."
- **Recursion depth.** Mentioned 1000 stack frames for a 20-char input; depth is n+1, the real limit is 2^n output size. Revision Q: "What is the main cost for large n?"
- **Loop version bugs.** Printed instead of returning (returns None); stray call left at bottom of file. Same stray call came back in the recursion version. The loop version file was overwritten by the recursion version (saved in wrong file). Revision Q: "Rewrite the loop version with a return."
- **Open, never answered:** Q8 (2^20), Q9 (time/memory/depth), Q12 (tree for 'ab'), Q13 (why append works with no return), Q14 (levels, complexity), Q15 (sub=[] inside helper), plus carried-over Q5 (tail recursion) and Q6 (print order).
- Decision: keep duplicates (always 2^n results); Subsets II revisits this.
- Strengths: wrote the pick/not-pick recursion correctly and it passed all 7 tests; clear base case [""] reasoning; understood why appending to the list being looped over never ends.

### P7 Subsets
- **Skipped Steps 1-5** (said same as P6); went straight to code. Fine, but the two bugs below were exactly what the skipped steps would have caught.
- **No copy on append.** `res.append(arr)` stores the shared list. Fixed to `arr.copy()` after hint. Revision Q: "Why does `res.append(path)` give 8 identical lists, and what do you write instead?"
- **No undo (backtracking).** Did not know how to undo the pick; needed `pop()` explained. Placed it after the recursive call correctly. Revision Q: "What is path after the pick branch returns, and why must pop come after the call, not before?"
- **Stray calls** `print(subsets(...))` at the bottom again (3rd time, also a debug print in the helper). Revision: remove before running tests.
- **Open, never answered:** Q1-Q5 of Step 1 (subset definition, same/different vs subsequences, count 2^n, tree for 'ab', why append needs no return), hand trace of [1,2], and the (a)/(b) pop-placement question was answered only by the code.
- Strengths: skip-then-pick recursion and base case right first try; `subsets([])` returns `[[]]` handled with no special case.

### P8 Subsets II
- **What a subset is.** Thought subsets were a range (1..10) and said `[1,10]` is not a subset; also treated order as mattering (`[2,1]`). Listed 9 subsets for `[1,2,2]` (extra 1). Revision Q: "Is [1,10] a subset of [1,2,10]? Is [10,1] different from [1,10]? Which values can appear?"
- **Assumed input sorted** from Example 1. Decision: never assume sorted unless stated; we sort ourselves.
- **Asked for interviewer answers, then full solution** after Steps 1-4; never answered Q4, Q5, Q8. Revision Q: "Why sort first? Explain skip rule i > start and nums[i]==nums[i-1], and why i == start is allowed."
- **Open, never answered:** Q12-Q14 (why sort, why [1,2,2] allowed, output for [2,2,2]), set cost (thought O(n^2); it is O(n) per subset), Step 1 Q3-Q5 (which results repeat, why second 2 causes it, 6 vs 8), Step 2-4 Q1, Q3-Q9 (esp. [2,2,2], 6 unique subsets, brute-force idea, cost).

- **Follow-up attempt.** Wrote a set-based solution from scratch in `temp/subsets2.py`. It sorts the input in place, explores every pick-or-skip branch, and deduplicates tuples at the leaves. This takes O(n·2ⁿ) time on average.
- **Verification.** Passed all 7 unit tests and 1,095 additional inputs checked against an independent combinations implementation. Practice cases included unsorted distinct values, all-equal values, and unsorted duplicates. Also reviewed singleton, negative values with zero, and the 10-element boundary. Check the actual subset contents as well as the count.

### P9 Letter Combinations of a Phone Number
- **Path type (fixed with `"".join(path)`).** Reused the Subsets list path, so it returns `[['a','d'], ...]` instead of `['ad', ...]`. Revision Q: "The problem asks for strings. How do you turn the path into one, or build a string instead?"
- **Empty input (fixed with `if len(digits) == 0: return []`).** `""` returned `[[]]`; it should return `[]`. Revision Q: "Why does the base case fire immediately for an empty input, and how do you guard it?"
- **Stray print** at the bottom again (4th and 5th time).
- **Complexity.** Asked for the explanation instead of deriving it. O(n·4^n) time, O(n) extra space plus output. Revision Q: "Why 4^n and not 3^n, and where does the extra factor of n come from?"
- Strengths: Steps 1-5 answered well (counts 9/16/12/27, the [""] start, fresh list vs infinite loop, DFS one branch at a time); recursion, keypad map, and backtracking (append/recurse/pop) correct on first try.

### P10 Combinations
- **Skipped Steps 1-5** (said it is similar to Subsets/Letter Combinations).
- **Root cause (own words): skipped the dry run.** Wrote the code and ran it without tracing it by hand. A dry run of combine(4, 3) would have shown [1,3,3] / [4,2,...] right away; instead I patched the symptom with a filter. Revision Q: "Dry-run combine(4, 3) on paper: loop range at each level and each path."
- **Wrong next start: `helper(num+1, path)` instead of `helper(i, path)`.** The next pick must come after the number just chosen, not after the parent's start. Because of this, numbers repeat ([1,3,3]) and appear out of order ([1,4,3]). Revision Q: "After picking i, where does the next number start, and why?"
- **Patched with a filter: `path[0] < path[-1]` in the base case.** It only checks the first and last items, so it happens to work for k=2. It breaks k=1 (returns []), and k=3 gives 15 results instead of 4. Revision Q: "Why is fixing the start index better than filtering at the leaf?"
- **Base case with no unconditional return.** When len(path)==k but the filter fails, recursion keeps going past k, so n=20, k=10 never finishes. Revision Q: "What happens if the base case doesn't always stop at len(path)==k?"
- **Stray print** at the bottom again (6th time).
- **Asked for full code** after the explanation and the step-by-step fix guide, without answering Q1-Q3 or "what does num mean?". Revision Q: "Rewrite combine from scratch without looking."
- Strengths: copy on append, append/recurse/pop backtracking, and the for-loop-with-start shape were all correct on the first try.

## Concepts mastered
- Base case n <= 0 prevents infinite recursion on negatives.
- Subsequence count is 2^n (skip or keep per character); pick/not-pick tree has n+1 levels.
- Recursion costs O(N) stack space; loop is O(1). Python has no tail-call optimization.
