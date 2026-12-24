<h1 align="center">Exercise Animations</h1>

<p align="center">
<b>Animated strength exercises that show which muscles do the work.</b><br>
Seamless loops for apps, websites, videos and print, in light and dark.
</p>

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
<picture><source media="(prefers-color-scheme: dark)" srcset="exercises/squat-barbell/dark.gif"><img src="exercises/squat-barbell/light.gif" alt="Barbell Squat" width="260"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="exercises/bench-press-barbell/dark.gif"><img src="exercises/bench-press-barbell/light.gif" alt="Barbell Bench Press" width="260"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="exercises/pull-up/dark.gif"><img src="exercises/pull-up/light.gif" alt="Pull-Up" width="260"></picture>
</p>
<!-- END hero -->

<p align="center">
<a href="#gallery">Gallery</a> · <a href="#roadmap">Roadmap</a> · <a href="#formats">Formats</a> · <a href="#exercises">Exercises</a> · <a href="#using-the-files">Using the files</a> · <a href="#licence">Licence</a> · <a href="#api-cost-of-the-exercise-library">API cost</a>
</p>

> [!NOTE]
> **Preview.** Five exercises in a first, flat look. A new anatomical look is being drawn now. With it, every exercise
> is redone and the library grows to all 1,324 exercises.

## At a glance

| | Now · 0.1 | Planned |
| --- | :---: | :---: |
| **Exercises** | 5 | **1,324** |
| **Figures** | one | **woman and man** |
| **Look** | flat | **anatomical**: shaded muscles, fibre lines |
| **Themes** | light and dark | light and dark |
| **Colours** | 1 | **8** |
| **Formats** | MP4 · GIF · thumbnail · strip | the same four **+ layered WebP** |

## Gallery

<!-- BEGIN gallery -->
**5 exercises** so far.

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

<sub><img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-177A44?style=flat-square" alt="#177A44"> primary muscles: they do most of the work · <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-7FC39B?style=flat-square" alt="#7FC39B"> secondary muscles: they assist or stabilise. These are the preview's colours; the new look highlights in orange.</sub>

## Roadmap

| | Step | What |
| :---: | --- | --- |
| 🚧 | **1 · The animations** | all 1,324 exercises, each as a **woman** and a **man**, in the new anatomical look, orange, light and dark, as MP4, GIF, thumbnail and strip |
| ⏳ | **2 · Eight colours** | every exercise in the eight colours below |
| ⏳ | **3 · Layered WebP** | one file per exercise and figure that an app can show in any colour |

### Eight colours

Every colour is a pair: full strength for the primary muscles, half strength for the secondary ones. The figure and the
background stay the same.

| Colour | Primary | Secondary |
| --- | --- | --- |
| **Orange** (default) | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-F07A1E?style=flat-square" alt="#F07A1E"> `#F07A1E` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-F7BC8E?style=flat-square" alt="#F7BC8E"> `#F7BC8E` |
| **Red** | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-E5484D?style=flat-square" alt="#E5484D"> `#E5484D` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-F2A3A6?style=flat-square" alt="#F2A3A6"> `#F2A3A6` |
| **Yellow** | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-EBC500?style=flat-square" alt="#EBC500"> `#EBC500` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-F5E280?style=flat-square" alt="#F5E280"> `#F5E280` |
| **Green** | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-30B36B?style=flat-square" alt="#30B36B"> `#30B36B` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-97D9B5?style=flat-square" alt="#97D9B5"> `#97D9B5` |
| **Teal** | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-14937A?style=flat-square" alt="#14937A"> `#14937A` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-89C9BC?style=flat-square" alt="#89C9BC"> `#89C9BC` |
| **Blue** | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-2F7BEA?style=flat-square" alt="#2F7BEA"> `#2F7BEA` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-97BDF4?style=flat-square" alt="#97BDF4"> `#97BDF4` |
| **Purple** | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-8B5CF6?style=flat-square" alt="#8B5CF6"> `#8B5CF6` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-C5ADFA?style=flat-square" alt="#C5ADFA"> `#C5ADFA` |
| **Pink** | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-E64C9A?style=flat-square" alt="#E64C9A"> `#E64C9A` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83%E2%80%83-F2A5CC?style=flat-square" alt="#F2A5CC"> `#F2A5CC` |

### The layered WebP

One animated WebP per exercise and figure holds every colour and both themes. Its red, green and blue channels are not
colours but layers: the body, the primary muscles and the secondary muscles, each with its shading; its transparency is
the figure. An app turns it into the picture with a single colour matrix (Core Image on iOS, `ColorMatrix` on Android):
grey body, any highlight colour, over a light or dark background.

### In numbers

<table>
<tr>
<td align="center"><h3>1,324</h3><sub>exercises</sub></td>
<td align="center"><h3>× 2</h3><sub>figures</sub></td>
<td align="center"><h3>× 65</h3><sub>files each</sub></td>
<td align="center"><h3>= 172,120</h3><sub>files, about 40 GB</sub></td>
</tr>
</table>

65 files per exercise and figure: 8 colours × light and dark × MP4, GIF, thumbnail and strip (64), plus the layered WebP
(1). That is more than a git repository should carry, so most of it will come as downloads on the releases page.

## Formats

Every exercise comes in a `light` and a `dark` theme. Today's files:

<!-- BEGIN formats -->
| File | What it is | Pixels | Motion | Size per file |
| --- | --- | --- | --- | --- |
| `<theme>.mp4` | Looping video | 720 × 720 | 24 fps, 4 s loop | 110–204 kB |
| `<theme>.gif` | Animated GIF | 360 × 360 | 24 fps, 4 s loop | 265–846 kB |
| `<theme>-thumb.png` | Thumbnail for list rows, heavier lines | 132 × 132 | still | 7–12 kB |
| `<theme>-strip.png` | Start, halfway and end in one picture | 2160 × 720 | still | 144–260 kB |
<!-- END formats -->

## Exercises

<!-- BEGIN exercises -->
<sub>Primary muscles in bold, secondary below. The animation follows your light or dark theme.</sub>

<table>
<tr><th></th><th align="left">Exercise</th><th align="left">Muscles</th><th align="left">Equipment</th><th align="left">Files</th></tr>
<tr>
<td width="96"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/squat-barbell/dark.gif"><img src="exercises/squat-barbell/light.gif" alt="Barbell Squat" width="88"></picture></td>
<td><a id="squat-barbell"></a><b>Barbell Squat</b><br><sub><code>squat-barbell</code> · v0.0 · Squat</sub></td>
<td><b>Quads</b><br><sub>Glutes, Hamstrings, Core</sub></td>
<td>Barbell</td>
<td><sub>light: <a href="exercises/squat-barbell/light.mp4">MP4</a> · <a href="exercises/squat-barbell/light.gif">GIF</a> · <a href="exercises/squat-barbell/light-strip.png">strip</a><br>dark: <a href="exercises/squat-barbell/dark.mp4">MP4</a> · <a href="exercises/squat-barbell/dark.gif">GIF</a> · <a href="exercises/squat-barbell/dark-strip.png">strip</a><br><a href="exercises/squat-barbell/exercise.json">exercise.json</a></sub></td>
</tr>
<tr>
<td width="96"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/bench-press-barbell/dark.gif"><img src="exercises/bench-press-barbell/light.gif" alt="Barbell Bench Press" width="88"></picture></td>
<td><a id="bench-press-barbell"></a><b>Barbell Bench Press</b><br><sub><code>bench-press-barbell</code> · v0.0 · Horizontal push</sub></td>
<td><b>Chest</b><br><sub>Triceps, Shoulders</sub></td>
<td>Barbell, Flat bench</td>
<td><sub>light: <a href="exercises/bench-press-barbell/light.mp4">MP4</a> · <a href="exercises/bench-press-barbell/light.gif">GIF</a> · <a href="exercises/bench-press-barbell/light-strip.png">strip</a><br>dark: <a href="exercises/bench-press-barbell/dark.mp4">MP4</a> · <a href="exercises/bench-press-barbell/dark.gif">GIF</a> · <a href="exercises/bench-press-barbell/dark-strip.png">strip</a><br><a href="exercises/bench-press-barbell/exercise.json">exercise.json</a></sub></td>
</tr>
<tr>
<td width="96"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/pull-up/dark.gif"><img src="exercises/pull-up/light.gif" alt="Pull-Up" width="88"></picture></td>
<td><a id="pull-up"></a><b>Pull-Up</b><br><sub><code>pull-up</code> · v0.0 · Vertical pull</sub></td>
<td><b>Lats</b><br><sub>Biceps, Forearms</sub></td>
<td>Pull-up bar</td>
<td><sub>light: <a href="exercises/pull-up/light.mp4">MP4</a> · <a href="exercises/pull-up/light.gif">GIF</a> · <a href="exercises/pull-up/light-strip.png">strip</a><br>dark: <a href="exercises/pull-up/dark.mp4">MP4</a> · <a href="exercises/pull-up/dark.gif">GIF</a> · <a href="exercises/pull-up/dark-strip.png">strip</a><br><a href="exercises/pull-up/exercise.json">exercise.json</a></sub></td>
</tr>
<tr>
<td width="96"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/deadlift/dark.gif"><img src="exercises/deadlift/light.gif" alt="Deadlift" width="88"></picture></td>
<td><a id="deadlift"></a><b>Deadlift</b><br><sub><code>deadlift</code> · v0.0 · Hip hinge</sub></td>
<td><b>Hamstrings, Glutes</b><br><sub>Lower back, Quads, Forearms</sub></td>
<td>Barbell</td>
<td><sub>light: <a href="exercises/deadlift/light.mp4">MP4</a> · <a href="exercises/deadlift/light.gif">GIF</a> · <a href="exercises/deadlift/light-strip.png">strip</a><br>dark: <a href="exercises/deadlift/dark.mp4">MP4</a> · <a href="exercises/deadlift/dark.gif">GIF</a> · <a href="exercises/deadlift/dark-strip.png">strip</a><br><a href="exercises/deadlift/exercise.json">exercise.json</a></sub></td>
</tr>
<tr>
<td width="96"><picture><source media="(prefers-color-scheme: dark)" srcset="exercises/curl-dumbbell/dark.gif"><img src="exercises/curl-dumbbell/light.gif" alt="Dumbbell Curl" width="88"></picture></td>
<td><a id="curl-dumbbell"></a><b>Dumbbell Curl</b><br><sub><code>curl-dumbbell</code> · v0.0 · Arm curl</sub></td>
<td><b>Biceps</b><br><sub>Forearms</sub></td>
<td>Dumbbells</td>
<td><sub>light: <a href="exercises/curl-dumbbell/light.mp4">MP4</a> · <a href="exercises/curl-dumbbell/light.gif">GIF</a> · <a href="exercises/curl-dumbbell/light-strip.png">strip</a><br>dark: <a href="exercises/curl-dumbbell/dark.mp4">MP4</a> · <a href="exercises/curl-dumbbell/dark.gif">GIF</a> · <a href="exercises/curl-dumbbell/dark-strip.png">strip</a><br><a href="exercises/curl-dumbbell/exercise.json">exercise.json</a></sub></td>
</tr>
</table>
<!-- END exercises -->

## Using the files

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

On a web page, follow the visitor's theme like this:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="exercises/squat-barbell/dark.gif">
  <img src="exercises/squat-barbell/light.gif" alt="Barbell Squat" width="360" height="360">
</picture>
```

```html
<video src="exercises/squat-barbell/light.mp4" autoplay loop muted playsinline></video>
```

## Versions

- The **library** has a version `MAJOR.MINOR`. MAJOR goes up when all exercises are redone (a new look), MINOR when
  single exercises change.
- Each **exercise** has its own version `MAJOR.n`, where `n` counts its updates within that MAJOR, starting at 0. Its
  history is in its `exercise.json`.
- Every library version is a git tag (`v0.1`, …) with a release. Older files are reachable there. Versions starting
  with `0.` are previews.

## Licence

| You use them … | What you may do | Credit | Price |
| --- | --- | --- | --- |
| **privately or otherwise non-commercially** | anything | not needed | free |
| **commercially, with credit** | use, change and share, under [CC BY 4.0](LICENSE) | required | free |
| **commercially, without credit** | use in your own products | not needed | **20 € once** |
| **customised** (your colours, poses, figure or look) | full access to the renders and the files they are made from | by agreement | **custom pricing** |

**The credit line.** Copy it as it is, and where the medium allows it, link to this repository and to the
[licence](https://creativecommons.org/licenses/by/4.0/). If you changed a picture, say so.

```text
© 2026 Robin Jüngerich · Exercise Animations · CC BY 4.0
```

**Without credit.** One payment of 20 € covers every exercise in this repository, including the ones added later.
There is no payment link yet: to buy it, contact me via my
[GitHub profile](https://github.com/RobinJue).

**Customisation.** Full access to the renders and everything behind them, to make the exercises in your own colours,
poses, figure or look, is priced per project. Ask via my [GitHub profile](https://github.com/RobinJue).

The details, and the draft of the commercial licence, are in [LICENSING.md](LICENSING.md).

<p align="center"><sub>© 2026 Robin Jüngerich · Exercise Animations · CC BY 4.0</sub></p>

---

<!-- api-costs:start -->
## API cost of the exercise library

What the AI agent work behind this project (the drawing pipeline, this library and the muscle database) costs at Claude API list prices (read 2026-12-24 from the pricing page), counted from the token usage in the agents' transcripts. Plan promotions such as the current 2x usage allowance, and any other discount, are left out: these are the prices the same work has on the API. Not counted: the main sessions that hand out the work (they run many topics at once).

**Spent so far: $97.58** across 14 agents and workflow runs.

**Still to come, estimated: $3,752** (range $3,175 to $4,618) for 1,324 animations, one Sonnet 5.6 builder and one Opus 5.6 checker each: about $1.21 + $0.97 per exercise, plus 10% / 30% / 60% for rework. These are assumptions until the first wave gives a measured cost per exercise. Colours and formats are made from the same render and add no API cost.

### By model

| Model | Requests | Input | Cache writes | Cache reads | Output | USD input | USD cache writes | USD cache reads | USD output | USD total | Share |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Fable 5.2 | 129 | 288 | 1.48M | 31.58M | 0.52M | 0.00 | 14.76 | 6.32 | 20.92 | **42.00** | 43% |
| Sonnet 5.6 | 708 | 1,486 | 4.61M | 165.43M | 1.06M | 0.00 | 11.52 | 16.54 | 10.64 | **38.71** | 40% |
| Opus 5.6 | 53 | 132 | 0.80M | 12.24M | 0.12M | 0.00 | 3.99 | 2.45 | 2.33 | **8.77** | 9% |
| Haiku 5.5 (prompt > 100k) | 275 | 550 | 3.46M | 32.81M | 1.48M | 0.00 | 2.16 | 1.64 | 3.70 | **7.50** | 8% |
| Haiku 5.5 | 68 | 136 | 4.55M | 1.98M | 23,040 | 0.00 | 0.57 | 0.02 | 0.01 | **0.60** | 1% |

Prices per million tokens (input / 5 min cache write / 1 h cache write / cache read / output):

- Fable 5.2: $8 / $10 / $16 / $0.2 / $40
- Haiku 5.5: $0.1 / $0.125 / $0.2 / $0.01 / $0.5
- Haiku 5.5 (prompt > 100k): $0.5 / $0.625 / $1 / $0.05 / $2.5
- Opus 5.6: $4 / $5 / $8 / $0.2 / $20
- Sonnet 5.6: $2 / $2.5 / $4 / $0.1 / $10

Most of an agent's input is its own conversation read back from the cache on every step, so cache reads and writes usually cost more than the output. Fable is the dearest model per token; the Haiku muscle rating of all exercises is the cheapest line.

### By work item

| Group | Work | Models | Requests | Output tokens | USD |
|---|---|---|---:|---:|---:|
| figure | Fable: anatomical look for the crunch | Fable 5.2 | 129 | 523,002 | 42.00 |
| figure | Exercise figure probe, black-and-white | Sonnet 5.6 | 92 | 120,351 | 4.58 |
| figure | Build exercise figure animation probe | Sonnet 5.6 | 15 | 63,403 | 1.31 |
| figure | Exercise figure animation probe | Sonnet 5.6 | 17 | 51,474 | 1.28 |
| figure | Check reference image provenance | Sonnet 5.6 | 3 | 3,812 | 0.27 |
| muscle map | Muscle map: shoulder, serratus, neck | Opus 5.6 | 53 | 116,560 | 8.77 |
| muscle map | Muscle map: back | Sonnet 5.6 | 140 | 163,922 | 6.58 |
| muscle map | Muscle map: buttock, thigh back | Sonnet 5.6 | 107 | 168,981 | 5.68 |
| muscle map | Muscle map: lower leg | Sonnet 5.6 | 91 | 128,933 | 5.54 |
| muscle map | Muscle map: arm | Sonnet 5.6 | 105 | 124,079 | 5.30 |
| muscle map | Muscle map: thigh front | Sonnet 5.6 | 83 | 144,935 | 4.89 |
| muscle database | Haiku: 1,331 exercises x 55 muscles, draft + verify | Haiku 5.5 | 343 | 1,502,484 | 8.10 |
| muscle database | Muscle database into the app (iOS + Android) | Sonnet 5.6 | 33 | 51,789 | 2.03 |
| library repo | Build the exercise library repo | Sonnet 5.6 | 22 | 42,588 | 1.26 |

| Group | USD |
|---|---:|
| figure | 49.44 |
| muscle map | 36.76 |
| muscle database | 10.13 |
| library repo | 1.26 |
<!-- api-costs:end -->
