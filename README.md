# Resolving stellar images with identical two-photon data

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) — proposers, 50% each, including equal supervision and computing resources.

[23-page note](proof.pdf) · [Text and references](proof.md) · [Rational witness checker](triples.py) · [Example with a missing site](gap.json) · [Integer walks](walks.py) · [Grid search](enumerate_pairs.py)

**Question.** Does the error in the real triple signal control the 2n-th power of the transport distance between images with at most n point sources, up to inversion, if their pair signals agree exactly? See §2 for the ideal thermal-light model and data domain. There is no lower bound on separation or brightness.

- §§4–7 give a reduction to one dimension and finite moments. Use §7, Eq. (6) to test more general counterexamples.
- §§8–13 establish the proposed bound for several classes, construct a sharp grid example for every n at least three, and explain why the factorization argument does not cover arbitrary images.
- §§14–21 give the upper bound with power 4n−4 even when pair data can change, an independent interpolation argument and a sharp example for that **different** experiment. These examples have unequal pair signals. All results here are for review.

## Reproduce

Use Python 3 with assertions enabled. The scripts require only the standard library; tested on Python 3.12.3.

~~~sh
python3 -I triples.py
python3 -I triples.py gap.json
python3 -I walks.py
python3 -I enumerate_pairs.py
~~~

1. The first command checks exact equality of all grouped difference weights, the two transport costs and the leading real triple difference for the positive-grid examples. Expect orders 6, 8, …, 24 with three deliberate rejections. The second command gives orders 3 and 3, leading triple order 6 and distance 3/13. This example is outside the small-factor proof and does not violate the proposed inequality.
2. The integer walk calculation uses neither spectral weights nor the determinant argument. For n=3,…,21 expect first differing even moments at 4n−2 and first differing pair and equal-leg real triple moments at 4n−4. An endpoint mutation breaks the even cancellation.
3. The last command groups 328,074 primitive images up to reflection by normalized difference weights. It finds 441 nontrivial equal-power pairs, all of order 6, under the finite restrictions of §22. Counting supports and primitive weights modulo reflection independently gave the same image count. This is not an exhaustive test over continuously variable fluxes and positions.

## Check a proposed fixed rational example

Supply a JSON file in the format of [gap.json](gap.json), with arrays **a** and **b** of [position, mass] pairs written as rational strings. Use distinct positions within each list, centered, supported on [−1,1], mass one and strictly positive weights. For a pair of at most four sources per image, with four in at least one, the command

~~~sh
python3 -I triples.py candidate.json 9
~~~

requires the first unequal even triple moment to have order at least nine. In general replace nine with 2n+1 using the **actual larger support count n** printed on success. A passing example with this threshold gives a disproof by §12 after checking the input and the mathematics. The script does not check arbitrary parameter families. An assertion failure can mean the input is invalid, that the claimed order is too high or that a check needs investigation. Neither a negative search nor a single small nonzero ratio proves a uniform bound.

## Record and regeneration

[Development excerpts](development.jsonl) contain 23 technical draft inputs, 11 public progress messages in Chinese and [20 sets of research checks](trace.jsonl) with selected outputs including the symbolic determinant tests. This is a partial log in UTC. The literature search covered optical intensity interferometry, closure phase sign choices, sparse Fourier magnitudes, weighted homometry, moment comparison and positive super-resolution, including citation links. We found no prior statement or proof of the precise exact-pair resolution bound. The search is not exhaustive.

~~~sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
~~~

Tools: OpenAI Codex (gpt-6.3-astra xhigh), Python, SymPy, Ruff, Pandoc, TeX Live, Poppler, ImageMagick and literature and repository tools. Text and data: CC BY 4.0. Code: Apache-2.0.
