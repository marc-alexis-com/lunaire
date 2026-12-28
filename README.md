# lunaire

A princess, a dragon and a knight walk out of [a 1470 painting](https://en.wikipedia.org/wiki/Saint_George_and_the_Dragon_(Uccello)) and into 63 absurd wallpapers.
Every image is a Python program. No image generator involved.

![A princess with a full moon for a head walks a small dragon on a leash. A knight with a teapot for a head pokes it with a noodle, from a horse on endless legs.](docs/teapot.jpg)

![Six more images: a dragon served as noodles, a flying pink whale with a pagoda, a bed with a dragon for a blanket, a reflection that lies, a tortoise carrying the night, a zip in the sky.](docs/grid.webp)

**[See all 63, and bend the dragon yourself →](https://lab.marc-alexis.com/lunaire/)**

## Run it

```sh
git clone https://github.com/marc-alexis-com/lunaire && cd lunaire
python -m venv .venv && . .venv/bin/activate
pip install -e .
python images/01a_noodle_dragon.py           # out/01a_noodle_dragon.png, 3840 × 2400
DRAFT=1 python images/01a_noodle_dragon.py   # small flat preview, faster
```

A full print takes up to a minute.

## Draw your own

[`examples/mine.py`](examples/mine.py) is a good place to start: change the numbers and run it again.

```python
from lunaire import *

s = Sheet(RED)  # a red sky
s.ellipse(2500, 800, 480, 480, 0, CREAM, 12)  # a moon
sleeping_face(s, 2500, 800, 450)  # which sleeps, of course
s.tube([(1250, 700), (480, 600), (1300, 1620), (3500, 1500)], [130, 160, 150, 14],
       GREEN, shade=DARK_GREEN, belly=YELLOW, scales=64)  # a dragon, or a noodle
paste(s, princess(), place(0.42, 3150, 2260, 0, 560, 2360))
print_sheet(s, "mine")  # badly, on purpose
```

## How it works

1. **Cut.** The painting is reduced to flat inks and a layer of black lines, then the three characters are cut out. The dragon lost its wings and tail in the dark of the cave: they are redrawn in code.

   ![Left, what is left of the characters. Right, the repaired ones.](docs/cast.png)

2. **Draw.** Everything else is points, joined by a smooth curve, filled and outlined. The dragon's body is a tube along a curve: a noodle, a road, a hoop, a tightrope.
3. **Stack.** From back to front, like a stage set.

   ![The noodle dragon, stopped at three moments.](docs/steps.png)

4. **Print it badly.** The line shakes, each ink lands a few pixels off, some of it is missing, the paper has grain.

| File | What it does |
|---|---|
| `lunaire/sheet.py` | the sheet: shapes, lines, the dragon tube |
| `lunaire/cast.py` | princess, dragon, knight, and where to put them |
| `lunaire/props.py` | calm faces, craters, flowers |
| `lunaire/press.py` | the bad print |
| `images/` | one script per image; `_food.py` and friends are shared by a series |

## Credits

By [Marc-Alexis](https://marc-alexis.com), after Paolo Uccello, *Saint George and the Dragon*, c. 1470, National Gallery, London.

Code under the [MIT license](LICENSE). Images under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

No dragon was kept on a leash for long. They hate that.
