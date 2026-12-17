# Wake the Cat (he will not)

[![make.fun](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3) [![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/isyaweb-a11y/worst-alarm-cat-1217/rank.svg)](https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3) [![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/isyaweb-a11y/worst-alarm-cat-1217/reward.svg)](https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

Entry for the make.fun bounty **World's Worst Alarm Clock: Wake the Cat**.

The joke is scale. The cat is enormous, sprawled belly-up across the
whole bed, drooling happily, one paw parked over its ear. The alarm
clock is tiny, and it has climbed onto that belly like it's a stage:
megaphone in one hand, cymbal in the other, bells going, sweat flying,
parts already coming off. It is giving the performance of its life to
an audience of one who is not even pretending to listen.

No caption, no text in the picture — the contrast has to do all the
work, which is exactly why the clock is so small and the cat is so
comfortable.

## How it runs

`main.py` is standard-library only. The scene is rendered ahead of
time and committed as `scene.jpg` (1024×1024 JPEG, well under the
1 MiB gate); running the program copies it to `/output/entry.png`,
which is where the harness looks for the entry image.

```sh
python3 main.py
```
