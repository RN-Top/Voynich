# Open-ended fingerprint comparison

Pre-registration: `analyses/fingerprint_prereg.md`. 47 candidate texts; Voynich half A 17700 words, half B 17364 words; windows of 4000 words.

- Voynich half A vs half B distance: 0.15
- Within-text 95th percentile (match threshold): 2.21
- Nearest to half A: **Italian Dante | plain** at 3.93; nearest to half B: Italian Dante | truncated at 3.87
- Confirmed on half B (top 3): **YES**
- Close match: **NO — nearest, but not a match**

## Full ranking (distance to half A, then half B)

| Rank | Candidate | A | B |
|---|---|---|---|
| 1 | Italian Dante | plain | 3.93 | 3.87 |
| 2 | Italian Dante | truncated | 3.94 | 3.87 |
| 3 | Latin Caesar | vowels dropped | 3.95 | 3.88 |
| 4 | Latin Isidore | letters sorted | 3.99 | 3.91 |
| 5 | Latin Bede | vowels dropped | 4.00 | 3.94 |
| 6 | Latin Isidore | vowels dropped | 4.05 | 3.99 |
| 7 | Italian Dante | letters sorted | 4.05 | 3.97 |
| 8 | Latin Caesar | letters sorted | 4.06 | 3.97 |
| 9 | Latin Bede | letters sorted | 4.08 | 4.00 |
| 10 | Italian Dante | vowels dropped | 4.15 | 4.09 |
| 11 | Latin Isidore | truncated | 4.26 | 4.20 |
| 12 | Latin Caesar | truncated | 4.27 | 4.21 |
| 13 | Latin Bede | truncated | 4.32 | 4.27 |
| 14 | Italian Dante | nulls 20% | 4.36 | 4.33 |
| 15 | GEN self-citation | 4.36 | 4.42 |
| 16 | Latin Isidore | plain | 4.40 | 4.36 |
| 17 | Italian Dante | verbose vowel1/cons2 | 4.41 | 4.34 |
| 18 | Latin Caesar | plain | 4.43 | 4.38 |
| 19 | Latin Bede | plain | 4.50 | 4.46 |
| 20 | Italian Dante | words reversed | 4.52 | 4.46 |
| 21 | Italian Dante | syllables as words | 4.79 | 4.72 |
| 22 | Latin Isidore | words reversed | 4.81 | 4.77 |
| 23 | GEN table (prefix+mid+suffix) | 4.82 | 4.75 |
| 24 | Latin Caesar | words reversed | 4.88 | 4.84 |
| 25 | Latin Bede | words reversed | 4.93 | 4.90 |
| 26 | Latin Bede | syllables as words | 5.00 | 4.94 |
| 27 | Italian Dante | verbose 2-sign | 5.05 | 4.98 |
| 28 | Latin Caesar | syllables as words | 5.07 | 5.02 |
| 29 | Latin Isidore | nulls 20% | 5.07 | 5.07 |
| 30 | Latin Isidore | verbose vowel1/cons2 | 5.08 | 5.04 |
| 31 | Latin Caesar | nulls 20% | 5.22 | 5.21 |
| 32 | Latin Caesar | verbose vowel1/cons2 | 5.26 | 5.22 |
| 33 | Latin Isidore | syllables as words | 5.30 | 5.24 |
| 34 | Latin Bede | verbose vowel1/cons2 | 5.33 | 5.29 |
| 35 | Latin Bede | nulls 20% | 5.33 | 5.33 |
| 36 | Latin Caesar | re-spaced 4-6 | 5.79 | 5.80 |
| 37 | Latin Bede | re-spaced 4-6 | 5.85 | 5.86 |
| 38 | Italian Dante | re-spaced 4-6 | 5.88 | 5.90 |
| 39 | Latin Isidore | re-spaced 4-6 | 5.88 | 5.89 |
| 40 | Latin Isidore | verbose 2-sign | 6.00 | 5.96 |
| 41 | Latin Caesar | verbose 2-sign | 6.34 | 6.30 |
| 42 | Latin Bede | verbose 2-sign | 6.43 | 6.40 |
| 43 | GEN random letters | 6.58 | 6.60 |
| 44 | Italian Dante | homophonic x3 | 7.71 | 7.72 |
| 45 | Latin Caesar | homophonic x3 | 8.37 | 8.40 |
| 46 | Latin Isidore | homophonic x3 | 8.45 | 8.47 |
| 47 | Latin Bede | homophonic x3 | 8.47 | 8.49 |

## Fingerprints

| Text | mean len | sd len | h1 | h2 | TTR | hapax | word H | exact rep | near rep | first H | last H |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VOYNICH half A | 4.438 | 1.623 | 3.879 | 2.207 | 0.379 | 0.710 | 9.296 | 0.009 | 0.042 | 3.419 | 2.485 |
| VOYNICH half B | 4.436 | 1.613 | 3.880 | 2.183 | 0.365 | 0.706 | 9.210 | 0.009 | 0.041 | 3.399 | 2.467 |
| Italian Dante | plain | 3.902 | 2.236 | 3.982 | 3.124 | 0.354 | 0.698 | 8.969 | 0.001 | 0.023 | 4.018 | 3.101 |
| Italian Dante | truncated | 3.173 | 1.300 | 3.968 | 3.053 | 0.314 | 0.613 | 8.844 | 0.001 | 0.024 | 4.018 | 3.101 |
| Latin Caesar | vowels dropped | 3.545 | 1.683 | 3.858 | 3.083 | 0.365 | 0.639 | 9.328 | 0.000 | 0.022 | 4.039 | 3.103 |
| Latin Isidore | letters sorted | 5.672 | 2.496 | 3.984 | 2.477 | 0.472 | 0.756 | 9.693 | 0.000 | 0.003 | 2.449 | 2.605 |
| Latin Bede | vowels dropped | 3.649 | 1.692 | 3.868 | 3.136 | 0.427 | 0.683 | 9.641 | 0.000 | 0.019 | 4.031 | 3.120 |
| Latin Isidore | vowels dropped | 3.419 | 1.474 | 3.921 | 3.089 | 0.387 | 0.686 | 9.292 | 0.000 | 0.022 | 4.034 | 3.222 |
| Italian Dante | letters sorted | 3.902 | 2.236 | 3.982 | 2.657 | 0.340 | 0.683 | 8.869 | 0.001 | 0.022 | 2.903 | 3.571 |
| Latin Caesar | letters sorted | 5.963 | 2.892 | 3.937 | 2.450 | 0.441 | 0.698 | 9.745 | 0.000 | 0.004 | 2.604 | 2.597 |
| Latin Bede | plain | 6.140 | 2.887 | 3.941 | 3.336 | 0.521 | 0.746 | 10.121 | 0.000 | 0.002 | 4.031 | 3.293 |
| Latin Caesar | plain | 5.963 | 2.892 | 3.937 | 3.274 | 0.446 | 0.702 | 9.775 | 0.000 | 0.004 | 4.039 | 3.279 |
| Latin Isidore | plain | 5.672 | 2.496 | 3.984 | 3.311 | 0.479 | 0.767 | 9.721 | 0.000 | 0.003 | 4.034 | 3.363 |
| Italian Dante | plain | 3.902 | 2.236 | 3.982 | 3.124 | 0.354 | 0.698 | 8.969 | 0.001 | 0.023 | 4.018 | 3.101 |
