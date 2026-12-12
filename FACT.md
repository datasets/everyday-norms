# Fact check: everyday-norms

Claims: description, README "What stands out", chart.

```sh
head -3 data/norms-worldwide.csv; grep -E "^(cry,at a funeral|sing,at a funeral|shout,in a library|kiss,in a job)" data/norms-worldwide.csv
grep -E "kiss,in a public park" data/norms-by-country.csv | sort -t, -k7 -n | head -3; head -6 data/societies.csv; tail -4 data/societies.csv
```

Cross-check: the paper's figures (doi:10.1038/s44271-025-00324-4) and the OSF file (source-sha256.txt).
