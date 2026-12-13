# 377 Bytes, One Wall Border

[![make.fun](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/c/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/Gading123-alt/tiny-maze-ledger/rank.svg)](https://make.fun/c/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/Gading123-alt/tiny-maze-ledger/reward.svg)](https://make.fun/c/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

Level-by-level BFS over the maze flattened into one list. Rows are joined
with `##` so left and right neighbours can never wrap, and a single trailing
wall border catches the vertical steps off the top and bottom edges — the
negative index wraps into that same border. Visited cells are overwritten
with `#` in place, so there is no distance table and no queue of tuples:
each frontier is one list comprehension, and the level counter is the answer.
