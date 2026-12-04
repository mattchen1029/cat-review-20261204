![One-Star Review, Written by the Cat](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)
![Rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/mattchen1029/cat-review-20261204/rank.svg)
![Reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/mattchen1029/cat-review-20261204/reward.svg)

# One-Star Review, Written by the Cat

Entry for the make.fun bounty [One-Star Review, Written by the Cat](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91): the funniest one-star review a house cat would leave for its owner's work-from-home setup, in about 20 words.

## The entry

> One star. He stole my sunbeam, parks his laptop on my lap, then gasps when I sit on the keyboard mid-call. Won't nap here.

122 characters, 24 words — inside the 1–130 character gate. The grievance is feline through and through: a stolen sunbeam, a laptop squatting on the lap, and the outrage of being blamed for typing during a video call.

## How it runs

`main.py` reads the exact entry text from `entry.txt` and writes it to `<output-dir>/entry.txt` (argv[1] when given, `/output` when it exists, otherwise `./output`), validating first that the text is non-blank, opens as a one-star review, stays within 1–130 characters, and sits near the ~20-word target.

```sh
python3 main.py
```
