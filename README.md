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
<img src="assets/api-costs-light.svg" alt="Spent so far $141.82, still to come an estimated $3,752" width="100%">
</picture>

<details>
<summary>How this is counted and estimated</summary>

What the AI agent work behind this project (the drawing pipeline, this library and the muscle database) costs at Claude API list prices (read 2026-12-24 from the pricing page), counted from the token usage in the agents' transcripts. Plan promotions such as the current 2x usage allowance, and any other discount, are left out: these are the prices the same work has on the API. Not counted: the main sessions that hand out the work (they run many topics at once).

**Spent so far: $141.82** across 23 agents and workflow runs.

**Still to come, estimated: $3,752** (range $3,175 to $4,618) for 1,324 animations, one Sonnet 5.6 builder and one Opus 5.6 checker each: about $1.21 + $0.97 per exercise, plus 10% / 30% / 60% for rework. These are assumptions until the first wave gives a measured cost per exercise. Colours and formats are made from the same render and add no API cost.

</details>

<details>
<summary>By model, with token counts and prices</summary>

| Model | Requests | Input | Cache writes | Cache reads | Output | USD input | USD cache writes | USD cache reads | USD output | USD total | Share |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sonnet 5.6 | 1,045 | 2,190 | 7.30M | 238.73M | 1.50M | 0.00 | 18.25 | 23.87 | 15.00 | **57.13** | 40% |
| Fable 5.2 | 207 | 454 | 2.08M | 50.68M | 0.62M | 0.00 | 20.83 | 10.14 | 24.98 | **55.95** | 39% |
| Opus 5.6 | 67 | 166 | 1.30M | 16.09M | 0.16M | 0.00 | 6.48 | 3.22 | 3.25 | **12.95** | 9% |
| Opus 5.5 | 90 | 188 | 0.34M | 21.55M | 84,052 | 0.00 | 1.71 | 4.31 | 1.68 | **7.70** | 5% |
| Haiku 5.5 (prompt > 100k) | 275 | 550 | 3.46M | 32.81M | 1.48M | 0.00 | 2.16 | 1.64 | 3.70 | **7.50** | 5% |
| Haiku 5.5 | 68 | 136 | 4.55M | 1.98M | 23,040 | 0.00 | 0.57 | 0.02 | 0.01 | **0.60** | 0% |

Prices per million tokens (input / 5 min cache write / 1 h cache write / cache read / output):

- Fable 5.2: $8 / $10 / $16 / $0.2 / $40
- Haiku 5.5: $0.1 / $0.125 / $0.2 / $0.01 / $0.5
- Haiku 5.5 (prompt > 100k): $0.5 / $0.625 / $1 / $0.05 / $2.5
- Opus 5.5: $4 / $5 / $8 / $0.2 / $20
- Opus 5.6: $4 / $5 / $8 / $0.2 / $20
- Sonnet 5.6: $2 / $2.5 / $4 / $0.1 / $10

Most of an agent's input is its own conversation read back from the cache on every step, so cache reads and writes usually cost more than the output. Fable is the dearest model per token; the Haiku muscle rating of all exercises is the cheapest line.

</details>

<details>
<summary>By work item</summary>

| Group | Work | Models | Requests | Output tokens | USD |
|---|---|---|---:|---:|---:|
| muscle maps | Muscle map: shoulder, serratus, neck | Opus 5.6 | 67 | 162,382 | 12.95 |
| muscle maps | Muscle map: back | Sonnet 5.6 | 180 | 224,515 | 8.92 |
| muscle maps | Muscle map: buttock, thigh back | Sonnet 5.6 | 153 | 253,546 | 8.43 |
| muscle maps | Muscle map: arm | Sonnet 5.6 | 155 | 173,926 | 7.72 |
| muscle maps | Muscle map: shoulder, serratus, neck, Opus (resumed) | Opus 5.5 | 90 | 84,052 | 7.70 |
| muscle maps | Muscle map: lower leg | Sonnet 5.6 | 104 | 139,270 | 6.87 |
| muscle maps | Muscle map: thigh front | Sonnet 5.6 | 108 | 180,855 | 6.45 |
| muscle maps | Muscle map: lower leg (resumed) | Sonnet 5.6 | 29 | 26,815 | 1.41 |
| muscle maps | Muscle map: buttock, thigh back (resumed) | Sonnet 5.6 | 34 | 27,533 | 1.39 |
| muscle maps | Muscle map: thigh front (resumed) | Sonnet 5.6 | 32 | 21,482 | 1.14 |
| muscle maps | Muscle map: arm (resumed after the usage stop) | Sonnet 5.6 | 23 | 16,621 | 1.03 |
| muscle maps | Muscle map: back (resumed) | Sonnet 5.6 | 20 | 14,404 | 0.84 |
| figure | Fable: anatomical look for the crunch | Fable 5.2 | 129 | 523,002 | 42.00 |
| figure | Exercise figure probe, black-and-white | Sonnet 5.6 | 92 | 120,351 | 4.58 |
| figure | Build exercise figure animation probe | Sonnet 5.6 | 15 | 63,403 | 1.31 |
| figure | Exercise figure animation probe | Sonnet 5.6 | 17 | 51,474 | 1.28 |
| figure | Check reference image provenance | Sonnet 5.6 | 3 | 3,812 | 0.27 |
| look | Fable max: anatomy look on the crunch (resumed after the usage stop) | Fable 5.2 | 78 | 101,402 | 13.95 |
| muscle database | Haiku: 1,331 exercises x 55 muscles, draft + verify | Haiku 5.5 | 343 | 1,502,484 | 8.10 |
| muscle database | Muscle database into the app (iOS + Android) | Sonnet 5.6 | 33 | 51,789 | 2.03 |
| library | Build the exercise library repo | Sonnet 5.6 | 22 | 42,588 | 1.26 |
| library | Library README redesign | Sonnet 5.6 | 10 | 20,321 | 0.67 |
| pipeline | Pipeline: muscles from the database, variants, incremental render, recolour, versions a.b.c | Sonnet 5.6 | 15 | 67,470 | 1.52 |

| Group | USD |
|---|---:|
| muscle maps | 64.85 |
| figure | 49.44 |
| look | 13.95 |
| muscle database | 10.13 |
| library | 1.93 |
| pipeline | 1.52 |

</details>
<!-- api-costs:end -->
