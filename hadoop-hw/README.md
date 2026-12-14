# Hadoop Training Answers

Cluster: Amazon EMR 7.14.0 (Hadoop 3.4.2), 1 primary + 1 core node (m5.xlarge).
Input: 3 Project Gutenberg books (5000-0.txt, 2600-0.txt, 1399-0.txt) in HDFS, split into 5 input splits.

## Exercise 1

| Counter | Run 1 (default reducers) | Run 2 (`-numReduceTasks 6`) |
|---|---|---|
| Launched map tasks | 5 | 5 |
| Launched reduce tasks | 1 | 6 |
| Merged Map outputs | 5 | 30 |
| Output data files | 1 (`part-00000`) | 6 (`part-00000` ... `part-00005`) |

**Q1. How many files are there now?**
6 data files (`part-00000` to `part-00005`), plus the `_SUCCESS` status file (7 items in the listing).

**Q2. Did the number of mappers change?**
No, it stayed at 5. The number of mappers is determined by the input splits (3 files cut into 5 splits), not by the reducer setting.

**Q3. Did the number of reducers change?**
Yes, from 1 to 6, because it was set explicitly with `-numReduceTasks 6`.

**Q4. Did the number of output files change? Why?**
Yes, from 1 to 6. Every reducer writes its own output file (`part-0000N`), so the number of output files equals the number of reducers.

**Q5. What does 'Merged Map outputs' represent and how is it calculated?**
It is the number of map-output segments that the reducers fetched from the mappers and merged. Each reducer pulls its own partition from every mapper's output, so it equals mappers x reducers: 5 x 1 = 5 in run 1 and 5 x 6 = 30 in run 2.

## Exercise 2

**Q1. Is the change in the mapper or the reducer?**
The mapper. The cleanup (strip trailing commas/dots, lowercase) happens per word before it is emitted, so the reducer is unchanged and simply sums counts of the normalized keys.

**Q2. Code:** [`mapper_ex2.py`](mapper_ex2.py), [`reducer_ex2.py`](reducer_ex2.py)

Result: top words are `the` 74369, `and` 42768, `of` 34588, `to` 31891, `a` 20738 ... Unique words dropped from 77,920 to 54,583 because case variants and punctuation variants merged.

## Exercise 3

**Q1. Is the change in the mapper or the reducer?**
The reducer. Only the reducer sees the final totals for all words (run with a single reducer via `-numReduceTasks 1`), so it collects the totals and emits only the 3 highest at the end. The mapper is the same as in Exercise 2.

**Q2. Code:** [`mapper_ex3.py`](mapper_ex3.py), [`reducer_ex3.py`](reducer_ex3.py)

**Q3. Output:**

![Exercise 3 output](ex3-output.png)

Text version of the same output:

```
$ hadoop fs -ls /user/hduser/gutenberg-output
Found 2 items
-rw-r--r--   1 hadoop hdfsadmingroup    0 /user/hduser/gutenberg-output/_SUCCESS
-rw-r--r--   1 hadoop hdfsadmingroup   29 /user/hduser/gutenberg-output/part-00000
$ hadoop fs -cat /user/hduser/gutenberg-output/*
the	74369
and	42768
of	34588
```

Command used:

```
hadoop jar /usr/lib/hadoop/hadoop-streaming.jar -file ./mapper_ex3.py -mapper ./mapper_ex3.py -file ./reducer_ex3.py -reducer ./reducer_ex3.py -input /user/hadoop/gutenberg/* -output /user/hduser/gutenberg-output -numReduceTasks 1
```

No external pipes, sort or filters were used. All of the sorting and selection is inside `reducer_ex3.py`.
