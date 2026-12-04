# Keyword vs vector search

| # | keyword (day 42) | vector, Milvus top 4 (day 45) | top score |
|---|------------------|-------------------------------|-----------|
| 1 | ✅ 01, 21, 11 | ✅ prices.xlsx, 01, policy.pdf, 02 | 0.691 |
| 2 | ❌ 24, 01, 21 | ✅ 02, policy.pdf | 0.743 |
| 3 | ❌ 24, 16, 35 | ✅ 02, policy.pdf | 0.733 |
| 4 | ❌ 24, 01, 35 | ✅ 05, 32, 01 | 0.650 |
| 5 | ❌ 24, 01, 16 | ✅ 11, 02, 05, 33 | 0.638 |
| 6 | ❌ 24, 16, 21 | ✅ 18, 05, 39 | 0.688 |
| 7 | ❌ 01, 35, 21 | ✅ 06, 10 | 0.670 |
| 8 | ❌ 24, 01, 16 | ✅ 29 | 0.727 |
| 9 | ❌ 01, 21, 11 | ✅ prices.xlsx, 06, 01 | 0.687 |
| 10 | n/a 24, 01, 35 | n/a 37, 18, 08, 20 | 0.656 |

Right documents found: keyword 1/9, vector 9/9 (question 10 has no right document)
