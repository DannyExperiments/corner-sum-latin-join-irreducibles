# Reading the animation

The first six frames examine the same cap at order six. The highlighted row shows the three coordinate moves drawn on the left, with fixed endpoint labels p and x. In axis order j, k, i the moves cost 1, 0 and 4. Two routes tie at 5. The ceiling is 6, so the entry is 5.

The final two frames use order five. The best path that uses each axis once costs 5. The other path visits the i=0 face and returns to the interior at cost 4. Both give the entry 4 after applying the ceiling. The numerical comparisons and path argument are proved in [Worked examples](../proof/PROOF.md#worked-examples).

The GIF is generated with Pillow by running the following from the repository root. Use the path to an installed Unicode TrueType font.

    python3 figures/generate.py --font /path/to/font.ttf
