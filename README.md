<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
<img src="assets/banner-light.svg" alt="Exercise Animations: see which muscles do the work" width="100%">
</picture>

<!-- BEGIN version -->
<p align="center">
<a href="CHANGELOG.md"><img alt="version: 0.1" src="https://img.shields.io/badge/version-0.1-F07A1E"></a>
<img alt="exercises: 5 of 1,324" src="https://img.shields.io/badge/exercises-5%20of%201%2C324-555555">
<a href="#licence"><img alt="licence: CC BY 4.0" src="https://img.shields.io/badge/licence-CC%20BY%204.0-555555"></a>
<img alt="status: preview" src="https://img.shields.io/badge/status-preview-999999">
</p>

<p align="center"><sub>2026-12-24 · <a href="CHANGELOG.md">Changelog</a> · <a href="https://github.com/RobinJue/exercise-animations/tags">Older versions</a></sub></p>
<!-- END version -->

<!-- BEGIN hero -->
<p align="center">
<a href="#squat-barbell"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/squat-barbell/dark.gif"><img src="exercises/squat-barbell/light.gif" alt="Barbell Squat" width="19%"></picture></a>
<a href="#bench-press-barbell"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/bench-press-barbell/dark.gif"><img src="exercises/bench-press-barbell/light.gif" alt="Barbell Bench Press" width="19%"></picture></a>
<a href="#pull-up"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/pull-up/dark.gif"><img src="exercises/pull-up/light.gif" alt="Pull-Up" width="19%"></picture></a>
<a href="#deadlift"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/deadlift/dark.gif"><img src="exercises/deadlift/light.gif" alt="Deadlift" width="19%"></picture></a>
<a href="#curl-dumbbell"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/curl-dumbbell/dark.gif"><img src="exercises/curl-dumbbell/light.gif" alt="Dumbbell Curl" width="19%"></picture></a>
</p>
<!-- END hero -->

<p align="center">
<a href="#gallery">Gallery</a> · <a href="#roadmap">Roadmap</a> · <a href="#colours">Colours</a> · <a href="#formats">Formats</a> · <a href="#exercises">Exercises</a> · <a href="#licence">Licence</a> · <a href="#api-cost-of-the-exercise-library">API cost</a>
</p>

## Gallery

<!-- BEGIN gallery -->
<table>
<tr>
<td align="center" width="20%"><a href="#squat-barbell"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/squat-barbell/dark-thumb.png"><img src="exercises/squat-barbell/light-thumb.png" alt="Barbell Squat" width="132"></picture><br><sub><b>Barbell Squat</b></sub></a></td>
<td align="center" width="20%"><a href="#bench-press-barbell"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/bench-press-barbell/dark-thumb.png"><img src="exercises/bench-press-barbell/light-thumb.png" alt="Barbell Bench Press" width="132"></picture><br><sub><b>Barbell Bench Press</b></sub></a></td>
<td align="center" width="20%"><a href="#pull-up"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/pull-up/dark-thumb.png"><img src="exercises/pull-up/light-thumb.png" alt="Pull-Up" width="132"></picture><br><sub><b>Pull-Up</b></sub></a></td>
<td align="center" width="20%"><a href="#deadlift"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/deadlift/dark-thumb.png"><img src="exercises/deadlift/light-thumb.png" alt="Deadlift" width="132"></picture><br><sub><b>Deadlift</b></sub></a></td>
<td align="center" width="20%"><a href="#curl-dumbbell"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/curl-dumbbell/dark-thumb.png"><img src="exercises/curl-dumbbell/light-thumb.png" alt="Dumbbell Curl" width="132"></picture><br><sub><b>Dumbbell Curl</b></sub></a></td>
</tr>
</table>
<!-- END gallery -->

<p align="center"><sub><b>Preview look:</b> <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-177A44?style=flat-square" alt=""> primary muscles · <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-7FC39B?style=flat-square" alt=""> secondary muscles. The new look highlights in orange.</sub></p>

## Roadmap

<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/roadmap-dark.svg">
<img src="assets/roadmap-light.svg" alt="Roadmap: 1, in progress, all 1,324 animations, woman and man, in a new anatomical look; 2, later, eight colours; 3, later, a layered WebP" width="100%">
</picture>

<p align="center"><picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/numbers-dark.svg">
<img src="assets/numbers-light.svg" alt="1,324 exercises × 2 figures × 65 files = 172,120 files, about 40 GB" width="100%">
</picture></p>

<details>
<summary>What the numbers mean for downloads</summary>

65 files per exercise and figure are more than a git repository should carry, so most of them will come as downloads on
the releases page.

</details>

<details>
<summary>The layered WebP: one file, any colour</summary>

One animated WebP per exercise and figure holds every colour and both themes. Its red, green and blue channels are
layers, not colours: the body, the primary muscles and the secondary muscles, each with its shading; its transparency is
the figure. An app turns it into the picture with a single colour matrix (Core Image on iOS, `ColorMatrix` on Android):
grey body, any highlight colour, over a light or dark background.

</details>

## Colours

<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/colours-dark.svg">
<img src="assets/colours-light.svg" alt="Eight colours: orange (default), red, yellow, green, teal, blue, purple and pink" width="100%">
</picture>

<details>
<summary>Hex codes: primary at full strength, secondary at half</summary>

| Colour | Primary | Secondary |
| --- | --- | --- |
| Orange (default) | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-F07A1E?style=flat-square" alt=""> `#F07A1E` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-F7BC8E?style=flat-square" alt=""> `#F7BC8E` |
| Red | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-E5484D?style=flat-square" alt=""> `#E5484D` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-F2A3A6?style=flat-square" alt=""> `#F2A3A6` |
| Yellow | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-EBC500?style=flat-square" alt=""> `#EBC500` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-F5E280?style=flat-square" alt=""> `#F5E280` |
| Green | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-30B36B?style=flat-square" alt=""> `#30B36B` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-97D9B5?style=flat-square" alt=""> `#97D9B5` |
| Teal | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-14937A?style=flat-square" alt=""> `#14937A` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-89C9BC?style=flat-square" alt=""> `#89C9BC` |
| Blue | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-2F7BEA?style=flat-square" alt=""> `#2F7BEA` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-97BDF4?style=flat-square" alt=""> `#97BDF4` |
| Purple | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-8B5CF6?style=flat-square" alt=""> `#8B5CF6` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-C5ADFA?style=flat-square" alt=""> `#C5ADFA` |
| Pink | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-E64C9A?style=flat-square" alt=""> `#E64C9A` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-F2A5CC?style=flat-square" alt=""> `#F2A5CC` |

The figure and the background stay the same in every colour.

</details>

## Formats

<!-- BEGIN formats -->
<table>
<tr>
<td align="center" width="25%"><h3>MP4</h3><sub>looping video<br><b>720 × 720</b><br>24 fps · 4 s loop<br>110–204 kB<br><code>&lt;theme&gt;.mp4</code></sub></td>
<td align="center" width="25%"><h3>GIF</h3><sub>animated<br><b>360 × 360</b><br>24 fps · 4 s loop<br>265–846 kB<br><code>&lt;theme&gt;.gif</code></sub></td>
<td align="center" width="25%"><h3>Thumbnail</h3><sub>list rows, heavier lines<br><b>132 × 132</b><br>still<br>7–12 kB<br><code>&lt;theme&gt;-thumb.png</code></sub></td>
<td align="center" width="25%"><h3>Strip</h3><sub>start · halfway · end<br><b>2160 × 720</b><br>still<br>144–260 kB<br><code>&lt;theme&gt;-strip.png</code></sub></td>
</tr>
</table>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/squat-barbell/dark-strip.png"><img src="exercises/squat-barbell/light-strip.png" alt="Barbell Squat: start, halfway, end" width="100%"></picture></p>
<!-- END formats -->

## Exercises

<!-- BEGIN exercises -->
<sub>Primary muscles in bold, secondary below. The animation follows your light or dark theme.</sub>

<table>
<tr><th></th><th align="left">Exercise</th><th align="left">Muscles</th><th align="left">Equipment</th><th align="left">Files</th></tr>
<tr>
<td width="136"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/squat-barbell/dark.gif"><img src="exercises/squat-barbell/light.gif" alt="Barbell Squat" width="128"></picture></td>
<td><a id="squat-barbell"></a><b>Barbell Squat</b><br><sub>v0.0 · Squat</sub></td>
<td><b>Quads</b><br><sub>Glutes, Hamstrings, Core</sub></td>
<td>Barbell</td>
<td><sub><b>light</b> <a href="exercises/squat-barbell/light.mp4">MP4</a> · <a href="exercises/squat-barbell/light.gif">GIF</a> · <a href="exercises/squat-barbell/light-strip.png">strip</a><br><b>dark</b> <a href="exercises/squat-barbell/dark.mp4">MP4</a> · <a href="exercises/squat-barbell/dark.gif">GIF</a> · <a href="exercises/squat-barbell/dark-strip.png">strip</a><br><a href="exercises/squat-barbell/exercise.json">exercise.json</a></sub></td>
</tr>
<tr>
<td width="136"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/bench-press-barbell/dark.gif"><img src="exercises/bench-press-barbell/light.gif" alt="Barbell Bench Press" width="128"></picture></td>
<td><a id="bench-press-barbell"></a><b>Barbell Bench Press</b><br><sub>v0.0 · Horizontal push</sub></td>
<td><b>Chest</b><br><sub>Triceps, Shoulders</sub></td>
<td>Barbell, Flat bench</td>
<td><sub><b>light</b> <a href="exercises/bench-press-barbell/light.mp4">MP4</a> · <a href="exercises/bench-press-barbell/light.gif">GIF</a> · <a href="exercises/bench-press-barbell/light-strip.png">strip</a><br><b>dark</b> <a href="exercises/bench-press-barbell/dark.mp4">MP4</a> · <a href="exercises/bench-press-barbell/dark.gif">GIF</a> · <a href="exercises/bench-press-barbell/dark-strip.png">strip</a><br><a href="exercises/bench-press-barbell/exercise.json">exercise.json</a></sub></td>
</tr>
<tr>
<td width="136"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/pull-up/dark.gif"><img src="exercises/pull-up/light.gif" alt="Pull-Up" width="128"></picture></td>
<td><a id="pull-up"></a><b>Pull-Up</b><br><sub>v0.0 · Vertical pull</sub></td>
<td><b>Lats</b><br><sub>Biceps, Forearms</sub></td>
<td>Pull-up bar</td>
<td><sub><b>light</b> <a href="exercises/pull-up/light.mp4">MP4</a> · <a href="exercises/pull-up/light.gif">GIF</a> · <a href="exercises/pull-up/light-strip.png">strip</a><br><b>dark</b> <a href="exercises/pull-up/dark.mp4">MP4</a> · <a href="exercises/pull-up/dark.gif">GIF</a> · <a href="exercises/pull-up/dark-strip.png">strip</a><br><a href="exercises/pull-up/exercise.json">exercise.json</a></sub></td>
</tr>
<tr>
<td width="136"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/deadlift/dark.gif"><img src="exercises/deadlift/light.gif" alt="Deadlift" width="128"></picture></td>
<td><a id="deadlift"></a><b>Deadlift</b><br><sub>v0.0 · Hip hinge</sub></td>
<td><b>Hamstrings, Glutes</b><br><sub>Lower back, Quads, Forearms</sub></td>
<td>Barbell</td>
<td><sub><b>light</b> <a href="exercises/deadlift/light.mp4">MP4</a> · <a href="exercises/deadlift/light.gif">GIF</a> · <a href="exercises/deadlift/light-strip.png">strip</a><br><b>dark</b> <a href="exercises/deadlift/dark.mp4">MP4</a> · <a href="exercises/deadlift/dark.gif">GIF</a> · <a href="exercises/deadlift/dark-strip.png">strip</a><br><a href="exercises/deadlift/exercise.json">exercise.json</a></sub></td>
</tr>
<tr>
<td width="136"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/curl-dumbbell/dark.gif"><img src="exercises/curl-dumbbell/light.gif" alt="Dumbbell Curl" width="128"></picture></td>
<td><a id="curl-dumbbell"></a><b>Dumbbell Curl</b><br><sub>v0.0 · Arm curl</sub></td>
<td><b>Biceps</b><br><sub>Forearms</sub></td>
<td>Dumbbells</td>
<td><sub><b>light</b> <a href="exercises/curl-dumbbell/light.mp4">MP4</a> · <a href="exercises/curl-dumbbell/light.gif">GIF</a> · <a href="exercises/curl-dumbbell/light-strip.png">strip</a><br><b>dark</b> <a href="exercises/curl-dumbbell/dark.mp4">MP4</a> · <a href="exercises/curl-dumbbell/dark.gif">GIF</a> · <a href="exercises/curl-dumbbell/dark-strip.png">strip</a><br><a href="exercises/curl-dumbbell/exercise.json">exercise.json</a></sub></td>
</tr>
</table>
<!-- END exercises -->

<details>
<summary>Using the files: folders, direct links, light and dark on the web</summary>

```text
index.json                      the whole catalogue with versions
CHANGELOG.md                    what changed in which version
exercises/<id>/exercise.json    names (de, en), version and history, muscles, equipment, movement pattern, files
exercises/<id>/<theme>*         the pictures: the same names in every folder
```

Download the repository, or link a single file:

<!-- BEGIN links -->
```text
https://raw.githubusercontent.com/RobinJue/exercise-animations/main/index.json
https://raw.githubusercontent.com/RobinJue/exercise-animations/main/exercises/squat-barbell/light.gif
https://raw.githubusercontent.com/RobinJue/exercise-animations/main/exercises/squat-barbell/dark.mp4

# the same file, pinned to a library version
https://raw.githubusercontent.com/RobinJue/exercise-animations/v0.1/exercises/squat-barbell/light.gif
```
<!-- END links -->

On a web page, follow the visitor's theme:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="exercises/squat-barbell/dark.gif">
  <img src="exercises/squat-barbell/light.gif" alt="Barbell Squat" width="360" height="360">
</picture>
```

```html
<video src="exercises/squat-barbell/light.mp4" autoplay loop muted playsinline></video>
```

</details>

<details>
<summary>Versions: how the library and each exercise are numbered</summary>

- The **library** has a version `MAJOR.MINOR`. MAJOR goes up when all exercises are redone (a new look), MINOR when
  single exercises change.
- Each **exercise** has its own version `MAJOR.n`, where `n` counts its updates within that MAJOR, starting at 0. Its
  history is in its `exercise.json`.
- Every library version is a git tag (`v0.1`, …) with a release. Older files are reachable there. Versions starting
  with `0.` are previews.

</details>

## Licence

<table>
<tr>
<td align="center" width="25%"><h3>Free</h3><b>Non-commercial</b><br><sub>anything<br>no credit needed</sub></td>
<td align="center" width="25%"><h3>Free</h3><b>Commercial, with credit</b><br><sub>use, change, share<br><a href="LICENSE">CC BY 4.0</a></sub></td>
<td align="center" width="25%"><h3>20 € once</h3><b>Commercial, no credit</b><br><sub>in your own products</sub></td>
<td align="center" width="25%"><h3>Custom pricing</h3><b>Customisation</b><br><sub>full access to the renders<br>and source files</sub></td>
</tr>
</table>

```text
© 2026 Robin Jüngerich · Exercise Animations · CC BY 4.0
```

<details>
<summary>How to credit, how to buy, what each case covers (<a href="LICENSING.md">LICENSING.md</a>)</summary>

**Credit.** Copy the line above as it is, and where the medium allows it, link to this repository and to the
[licence](https://creativecommons.org/licenses/by/4.0/). If you changed a picture, say so.

**Without credit.** One payment of 20 € covers every exercise in this repository, including the ones added later.
There is no payment link yet: to buy it, contact me via my [GitHub profile](https://github.com/RobinJue).

**Customisation.** Full access to the renders and the files they are made from, to make the exercises in your own
colours, poses, figure or look, is priced per project, by agreement. Ask via my
[GitHub profile](https://github.com/RobinJue).

The details, and the draft of the commercial licence, are in [LICENSING.md](LICENSING.md).

</details>

<p align="center"><sub>© 2026 Robin Jüngerich · Exercise Animations · CC BY 4.0</sub></p>

---

<!-- api-costs:start -->
## API cost of the exercise library

<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/api-costs-dark.svg">
<img src="assets/api-costs-light.svg" alt="$2,251 of agent work at API list prices; $20.00 really paid for rented GPUs; still to come an estimated $9,413 at list prices" width="100%">
</picture>

**At API list prices: $2,250.68.** This is what the AI agent work behind the drawing pipeline, this library and the muscle database would cost if every request were billed at the Claude API's list prices. It ran on a subscription, so it is not money that was paid.

**Money really paid: $20.00**, for rented cloud GPUs for rendering (RunPod credit).

**Still to come, estimated: $9,413 at list prices** (range $2,697 to $21,162).

<details>
<summary>How this is counted and estimated</summary>

List prices per model were read 2026-12-24 from the pricing page and applied to the token usage in the agents' transcripts; every request is counted once and discounts are left out. The conversations of the agents that lead a group are counted. Not counted: the top-level conversations that also run unrelated work.

The estimate is for the 1,251 of 1,324 exercises that no animation recipe covers yet (64 recipes cover 73, aliases included). It uses three measured rates per recipe:

| Case | Measured on | Per recipe | For the rest |
|---|---|---:|---:|
| Low | a batch of 40 recipes that needed nothing new: builders, blind checks and fixes, $86.23 | $2.16 | $2,697 |
| Middle | all recipe work so far with its lead, $481.58 / 64 | $7.52 | $9,413 |
| High | the same plus the equipment, pose and check work, $601.05 | $16.92 | $21,162 |

The form research for all exercises is done and left out, as is the one-time work on the look, the figures and the muscle maps. It is an estimate, not a quote: only about one exercise in fourteen can be built without new library work, so the low case is a floor; library work is reused between exercises, so the high case is cautious. Rendering adds no API cost.

</details>

<details>
<summary>By part of the project</summary>

| Group | USD |
|---|---:|
| equipment | 601.05 |
| exercises | 599.77 |
| look | 520.35 |
| female figure | 327.85 |
| muscle maps | 75.06 |
| figure | 49.44 |
| render workers | 44.81 |
| review | 14.40 |
| muscle database | 10.13 |
| upkeep | 3.47 |
| library | 1.93 |
| pipeline | 1.52 |
| publish | 0.89 |
| **Total** | **2,250.68** |

</details>

<details>
<summary>By model, with token counts and prices</summary>

| Model | Requests | Input | Cache writes | Cache reads | Output | USD input | USD cache writes | USD cache reads | USD output | USD total | Share |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sonnet 5.6 | 17,708 | 35,314 | 276.79M | 3,758.26M | 18.42M | 0.07 | 699.55 | 375.83 | 171.75 | **1,295.00** | 58% |
| Fable 5.2 | 3,894 | 7,716 | 13.31M | 987.95M | 4.44M | 0.06 | 133.15 | 197.59 | 156.84 | **529.64** | 24% |
| Opus 5.5 | 4,627 | 9,508 | 16.44M | 1,100.57M | 3.73M | 0.04 | 109.49 | 220.11 | 74.70 | **404.34** | 18% |
| Opus 5.6 | 67 | 0 | 0 | 0 | 0.16M | 0.00 | 0.00 | 0.00 | 0.00 | **12.95** | 1% |
| Haiku 5.5 (prompt > 100k) | 397 | 110 | 0.26M | 7.20M | 1.53M | 0.00 | 0.16 | 0.36 | 0.08 | **8.70** | 0% |
| Haiku 5.5 | 16 | 32 | 0.31M | 0.17M | 18,813 | 0.00 | 0.04 | 0.00 | 0.01 | **0.05** | 0% |

$110.86 of the totals comes from early runs whose transcripts no longer exist: it was counted then, and only their requests, output tokens and USD are known, so the other columns leave it out.

Prices per million tokens (input / 5 min cache write / 1 h cache write / cache read / output):

- Fable 5.2: $8 / $10 / $16 / $0.2 / $40
- Haiku 5.5: $0.1 / $0.125 / $0.2 / $0.01 / $0.5
- Haiku 5.5 (prompt > 100k): $0.5 / $0.625 / $1 / $0.05 / $2.5
- Opus 5.5: $4 / $5 / $8 / $0.2 / $20
- Opus 5.6: $4 / $5 / $8 / $0.2 / $20
- Sonnet 5.6: $2 / $2.5 / $4 / $0.1 / $10

Most of an agent's input is its own conversation read back from the cache on every step, so cache reads and writes usually cost more than the output.

</details>
<!-- api-costs:end -->
