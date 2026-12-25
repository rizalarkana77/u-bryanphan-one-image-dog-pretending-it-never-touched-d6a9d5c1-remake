# One Image: Dog Pretending It Never Touched the Sofa Cushion (Remake)

![make.fun badge](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1.svg)
![rank](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/rizalarkana77/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1-remake/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/rizalarkana77/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1-remake/reward.svg)

Remake entry for the make.fun competition
[One Image Dog Pretending It Never Touched the Sofa Cushion](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1).

![entry](entry.png)

## The interrogation

A dark room. One hanging lamp. A metal table.

On the left, the suspect: a small scruffy terrier sitting upright
on a chair, front paws flat on the table, head turned pointedly
away from the evidence. Guilty side-eye. A bead of sweat on his
forehead. And -- the detail he forgot -- a tuft of white stuffing
still stuck to his chin.

On the right, under the spotlight, Exhibit A: a teal sofa cushion
ripped wide open, stuffing bursting out across the table. A trail
of fluff leads across the floor, straight to his chair.

He has never seen that cushion before in his life. He would like
a lawyer.

The original entry posed the dog proudly in the middle of the
explosion. This remake changes the scene entirely -- a suspect, an
interrogation, and evidence he refuses to look at -- so the denial
itself becomes the joke, readable in one glance with no text.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the shipped
`entry.png` against the gate -- PNG or JPEG signature, dimensions
exactly 1024x1024, at most 1 MiB, JPEG end marker -- then copies
it to `$MAKEFUN_OUTPUT_DIR/entry.png` (falling back to `/output`),
creating the output directory if needed, and verifies the copied
bytes hash-identical to the shipped image. Deterministic:
identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).
