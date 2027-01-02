<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
<img src="assets/banner-light.svg" alt="Free Exercise Animations: see which muscles do the work" width="100%">
</picture>

<!-- BEGIN version -->
<p align="center">
<a href="CHANGELOG.md"><img alt="version: 0.3" src="https://img.shields.io/badge/version-0.3-E5484D"></a>
<img alt="exercises: 197 of 1,325" src="https://img.shields.io/badge/exercises-197%20of%201%2C325-555555">
<a href="#licence"><img alt="licence: CC BY 4.0" src="https://img.shields.io/badge/licence-CC%20BY%204.0-555555"></a>
<img alt="status: preview" src="https://img.shields.io/badge/status-preview-999999">
</p>

<p align="center"><sub>2026-12-27 · <a href="CHANGELOG.md">Changelog</a> · <a href="https://github.com/RobinJue/free-exercise-animations/tags">Older versions</a></sub></p>

<p align="center">
<a href="https://www.robin-juengerich.com/exercise-animations/request"><img alt="Request an exercise" src="https://img.shields.io/badge/Request%20an%20exercise-E5484D?style=for-the-badge"></a>
</p>
<!-- END version -->

<!-- BEGIN hero -->
<p align="center">
<a href="exercises/back/back_pull-up_body-weight"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/pull-up-man-dark.gif"><img src="assets/readme/pull-up-man-light.gif" alt="Pull-Up, man" width="18%"></picture></a>
<a href="exercises/legs/legs_leg-extension_leverage-machine"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/leg-extension-man-dark.gif"><img src="assets/readme/leg-extension-man-light.gif" alt="Leg Extension, man" width="18%"></picture></a>
<a href="exercises/chest/chest_bench-press_barbell"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/bench-press-barbell-man-dark.gif"><img src="assets/readme/bench-press-barbell-man-light.gif" alt="Barbell Bench Press, man" width="18%"></picture></a>
<a href="exercises/shoulders/shoulders_lateral-raise_dumbbell"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/lateral-raise-dumbbell-man-dark.gif"><img src="assets/readme/lateral-raise-dumbbell-man-light.gif" alt="Dumbbell Lateral Raise, man" width="18%"></picture></a>
<a href="exercises/biceps/biceps_curl_cable"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/curl-cable-man-dark.gif"><img src="assets/readme/curl-cable-man-light.gif" alt="Cable Curl, man" width="18%"></picture></a><br>
<a href="exercises/back/back_pull-up_body-weight"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/pull-up-woman-dark.gif"><img src="assets/readme/pull-up-woman-light.gif" alt="Pull-Up, woman" width="18%"></picture></a>
<a href="exercises/legs/legs_leg-extension_leverage-machine"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/leg-extension-woman-dark.gif"><img src="assets/readme/leg-extension-woman-light.gif" alt="Leg Extension, woman" width="18%"></picture></a>
<a href="exercises/chest/chest_bench-press_barbell"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/bench-press-barbell-woman-dark.gif"><img src="assets/readme/bench-press-barbell-woman-light.gif" alt="Barbell Bench Press, woman" width="18%"></picture></a>
<a href="exercises/shoulders/shoulders_lateral-raise_dumbbell"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/lateral-raise-dumbbell-woman-dark.gif"><img src="assets/readme/lateral-raise-dumbbell-woman-light.gif" alt="Dumbbell Lateral Raise, woman" width="18%"></picture></a>
<a href="exercises/biceps/biceps_curl_cable"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/curl-cable-woman-dark.gif"><img src="assets/readme/curl-cable-woman-light.gif" alt="Cable Curl, woman" width="18%"></picture></a>
</p>
<!-- END hero -->

<p align="center"><sub><img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-E5484D?style=flat-square" alt=""> primary muscles · <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-F2A3A6?style=flat-square" alt=""> secondary muscles.</sub></p>

<!-- BEGIN featured -->

<!-- END featured -->

<p align="center">
<a href="#roadmap">Roadmap</a> · <a href="#colours">Colours</a> · <a href="#formats">Formats</a> · <a href="#licence">Licence</a> · <a href="#api-cost-of-the-exercise-library">API cost</a>
</p>

## Roadmap

<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/roadmap-dark.svg">
<img src="assets/roadmap-light.svg" alt="197 of 1,325 exercises (15 %)" width="100%">
</picture>

<p align="center"><picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/numbers-dark.svg">
<img src="assets/numbers-light.svg" alt="1,325 exercises × 2 figures × 64 files = 169,600 files, about 28 GB" width="100%">
</picture></p>

<details>
<summary>What the numbers mean for downloads</summary>

64 files per exercise and figure are more than a git repository should carry. The repository holds the red GIF and a
small still; every colour and format comes in zips by muscle group and equipment on the
[releases page](https://github.com/RobinJue/free-exercise-animations/releases).

</details>

<details>
<summary>The layered WebP: one file, any colour</summary>

One animated WebP per exercise and figure holds every colour and both themes. Its red, green and blue channels are
layers, not colours: the body, the primary muscles and the secondary muscles, each with its shading; its transparency is
the figure. An app turns it into the picture with a single colour matrix (Core Image on iOS, `ColorMatrix` on Android):
grey body, any highlight colour, over a light or dark background.

It comes with the [20 € licence](#licence), or free for non-profit and open-source projects by written permission
([LICENSING.md](LICENSING.md#non-profit-and-open-source-projects)); it is not in this repository or its zips.

</details>

## Colours

<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/colours-dark.svg">
<img src="assets/colours-light.svg" alt="Eight colours: red (default), orange, yellow, green, teal, blue, purple and pink" width="100%">
</picture>

<details>
<summary>Hex codes: primary at full strength, secondary at half</summary>

| Colour | Primary | Secondary |
| --- | --- | --- |
| Red (default) | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-E5484D?style=flat-square" alt=""> `#E5484D` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-F2A3A6?style=flat-square" alt=""> `#F2A3A6` |
| Orange | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-F07A1E?style=flat-square" alt=""> `#F07A1E` | <img src="https://img.shields.io/badge/%E2%80%83%E2%80%83-F7BC8E?style=flat-square" alt=""> `#F7BC8E` |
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
<tr><th align="left">Format</th><th>Pixels</th><th>File size</th></tr>
<tr><td><b>MP4</b><br><sub>video</sub></td><td align="center">360×360</td><td align="center">11–316&nbsp;kB</td></tr>
<tr><td><b>GIF</b><br><sub>animated</sub></td><td align="center">360×360</td><td align="center">15–3275&nbsp;kB</td></tr>
<tr><td><b>Thumbnail</b><br><sub>for lists</sub></td><td align="center">132×132</td><td align="center">6–19&nbsp;kB</td></tr>
<tr><td><b>Strip</b><br><sub>3 poses</sub></td><td align="center">1080×360</td><td align="center">34–208&nbsp;kB</td></tr>
</table>
<p><sub>MP4 and GIF: 24 fps · 2.83–11.42 s loop.<br>MP4 and Strip: in the zips.<br>GIF and Thumbnail: in the repository and the zips.</sub></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/squat-barbell-man-dark-strip.png"><img src="assets/readme/squat-barbell-man-light-strip.png" alt="Barbell Squat: start, halfway, end" width="100%"></picture></p>

<sub>The repository holds the red GIF and still of each figure. All 8 colours, light and dark, in all four formats come in the zips on the <a href="https://github.com/RobinJue/free-exercise-animations/releases">releases page</a>.</sub>

<details>
<summary>The zips, by muscle group and equipment</summary>

- back · barbell: [back_barbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/back_barbell_0-3.zip)
- back · body-weight: [back_body-weight_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/back_body-weight_0-3.zip)
- back · cable: [back_cable_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/back_cable_0-3.zip)
- back · dumbbell: [back_dumbbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/back_dumbbell_0-3.zip)
- back · kettlebell: [back_kettlebell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/back_kettlebell_0-3.zip)
- biceps · band: [biceps_band_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/biceps_band_0-3.zip)
- biceps · barbell: [biceps_barbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/biceps_barbell_0-3.zip)
- biceps · cable: [biceps_cable_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/biceps_cable_0-3.zip)
- biceps · dumbbell: [biceps_dumbbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/biceps_dumbbell_0-3.zip)
- biceps · resistance-band: [biceps_resistance-band_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/biceps_resistance-band_0-3.zip)
- chest · band: [chest_band_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/chest_band_0-3.zip)
- chest · barbell: [chest_barbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/chest_barbell_0-3.zip)
- chest · body-weight: [chest_body-weight_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/chest_body-weight_0-3.zip)
- chest · cable: [chest_cable_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/chest_cable_0-3.zip)
- chest · dumbbell: [chest_dumbbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/chest_dumbbell_0-3.zip)
- chest · leverage-machine: [chest_leverage-machine_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/chest_leverage-machine_0-3.zip)
- chest · smith-machine: [chest_smith-machine_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/chest_smith-machine_0-3.zip)
- core · body-weight: [core_body-weight_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/core_body-weight_0-3.zip)
- core · cable: [core_cable_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/core_cable_0-3.zip)
- core · weighted: [core_weighted_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/core_weighted_0-3.zip)
- forearms · barbell: [forearms_barbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/forearms_barbell_0-3.zip)
- forearms · dumbbell: [forearms_dumbbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/forearms_dumbbell_0-3.zip)
- legs · band: [legs_band_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/legs_band_0-3.zip)
- legs · barbell: [legs_barbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/legs_barbell_0-3.zip)
- legs · body-weight: [legs_body-weight_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/legs_body-weight_0-3.zip)
- legs · cable: [legs_cable_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/legs_cable_0-3.zip)
- legs · dumbbell: [legs_dumbbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/legs_dumbbell_0-3.zip)
- legs · leverage-machine: [legs_leverage-machine_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/legs_leverage-machine_0-3.zip)
- legs · sled-machine: [legs_sled-machine_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/legs_sled-machine_0-3.zip)
- legs · smith-machine: [legs_smith-machine_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/legs_smith-machine_0-3.zip)
- legs · weighted: [legs_weighted_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/legs_weighted_0-3.zip)
- shoulders · barbell: [shoulders_barbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/shoulders_barbell_0-3.zip)
- shoulders · cable: [shoulders_cable_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/shoulders_cable_0-3.zip)
- shoulders · dumbbell: [shoulders_dumbbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/shoulders_dumbbell_0-3.zip)
- shoulders · leverage-machine: [shoulders_leverage-machine_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/shoulders_leverage-machine_0-3.zip)
- shoulders · weighted: [shoulders_weighted_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/shoulders_weighted_0-3.zip)
- triceps · band: [triceps_band_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/triceps_band_0-3.zip)
- triceps · barbell: [triceps_barbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/triceps_barbell_0-3.zip)
- triceps · body-weight: [triceps_body-weight_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/triceps_body-weight_0-3.zip)
- triceps · cable: [triceps_cable_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/triceps_cable_0-3.zip)
- triceps · dumbbell: [triceps_dumbbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/triceps_dumbbell_0-3.zip)
- triceps · ez-barbell: [triceps_ez-barbell_0-3.zip](https://github.com/RobinJue/free-exercise-animations/releases/download/v0.3/triceps_ez-barbell_0-3.zip)

</details>
<!-- END formats -->

<details>
<summary>Using the files: folders, direct links, light and dark on the web</summary>

```text
index.json                      the whole catalogue with versions, and the earlier pull-up preview
CHANGELOG.md                    what changed in which version
exercises/<group>/<name>/       <name> is <group>_<exercise>_<equipment>, for example biceps_curl_dumbbell
    exercise.json               id, names (de, en), version and history, muscles, equipment, files, its zip
    <name>_<man|woman>.gif          the animation, in red
    <name>_<man|woman>_thumb.png    the still
exercises/pull-up/<theme>*      the earlier preview look: one figure, its own names

<group>_<equipment>_<version>.zip   on the releases page: <name>/<man|woman>/ with
    <name>_<man|woman>_<colour>_<light|dark>_<exercise version>.mp4, .gif, _thumb.png, _strip.png
```

A release carries the zips that changed with it; `exercise.json` and `index.json` name the current one.

Download the repository, or link a single file:

<!-- BEGIN links -->
```text
https://raw.githubusercontent.com/RobinJue/free-exercise-animations/main/index.json
https://raw.githubusercontent.com/RobinJue/free-exercise-animations/main/exercises/legs/legs_squat_barbell/legs_squat_barbell_man.gif
https://raw.githubusercontent.com/RobinJue/free-exercise-animations/main/exercises/legs/legs_squat_barbell/legs_squat_barbell_woman_thumb.png

# the same file, pinned to a library version
https://raw.githubusercontent.com/RobinJue/free-exercise-animations/v0.3/exercises/legs/legs_squat_barbell/legs_squat_barbell_man.gif
```
<!-- END links -->

On a web page:

```html
<img src="exercises/legs/legs_squat_barbell/legs_squat_barbell_man.gif" alt="Barbell Squat" width="360" height="360">
```

To follow the visitor's light or dark theme, take both GIFs from the zip and serve them yourself:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="legs_squat_barbell_man_red_dark_0-0-1.gif">
  <img src="legs_squat_barbell_man_red_light_0-0-1.gif" alt="Barbell Squat" width="360" height="360">
</picture>
```

The MP4 is smaller than the GIF; it comes from the zip too:

```html
<video src="legs_squat_barbell_man_red_light_0-0-1.mp4" width="360" height="360" autoplay loop muted playsinline></video>
```

</details>

<details>
<summary>Versions: how the library and each exercise are numbered</summary>

- The **library** has a version `MAJOR.MINOR`. It changes when the library itself gets something new: MAJOR when all
  exercises are redone (a new look), MINOR for a new feature, layout or format. New and redrawn exercises are added to
  the current version.
- Each **exercise** has its own version `a.b.c`: a for a new look or figure, b for a muscle-map update that affects it,
  c for its own changes. Versions starting with `0.` are previews. Its history is in its `exercise.json`.
- Every library version is a git tag (`v0.1`, …) with a release. The tag stays where it was set, so exercises added
  to a version afterwards are on the main branch and in that release's zips, not at the tag. Versions starting with
  `0.` are previews.

</details>

## Licence

The idea behind this library: make it available to as many people as possible, for as many projects as possible. That's
why most of it is free, including for commercial projects that give credit. If you need it without credit, there is a
cheap paid licence, and that money helps cover some of the costs of creating and maintaining the library.

<table>
<tr>
<td align="center" valign="top" width="20%"><h3>Free</h3><b>Non&#8209;commercial<br>use</b><br><sub>anything&nbsp;goes<br>no&nbsp;credit&nbsp;needed</sub></td>
<td align="center" valign="top" width="20%"><h3>Free</h3><b>Non&#8209;profit&nbsp;or<br>open&nbsp;source</b><br><sub>plus&nbsp;renders&nbsp;and<br>recolourable&nbsp;WebP<br><a href="https://www.robin-juengerich.com/#contact">just&nbsp;reach&nbsp;out</a></sub></td>
<td align="center" valign="top" width="20%"><h3>Free</h3><b>Commercial,<br>with&nbsp;credit</b><br><sub>use,&nbsp;change,&nbsp;share<br><a href="LICENSE">CC&nbsp;BY&nbsp;4.0</a></sub></td>
<td align="center" valign="top" width="20%"><h3>20&nbsp;€&nbsp;once</h3><b>Commercial,<br>no&nbsp;credit</b><br><sub>in&nbsp;your&nbsp;own&nbsp;products<br>for&nbsp;the&nbsp;current&nbsp;version<br>with&nbsp;the&nbsp;WebP&nbsp;files</sub></td>
<td align="center" valign="top" width="20%"><h3>Custom&nbsp;pricing</h3><b>Your&nbsp;own<br>version</b><br><sub>all&nbsp;renders&nbsp;and<br>source&nbsp;files</sub></td>
</tr>
</table>

<p align="center"><sub>The 20&nbsp;€ licence has no payment link yet: <a href="https://www.robin-juengerich.com/#contact">write to me</a>.</sub></p>

<p align="center"><a href="https://buymeacoffee.com/robinjue"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy me a coffee" height="48"></a></p>

```text
© 2026 Robin Jüngerich · Exercise Animations · CC BY 4.0
```

<details>
<summary>How to credit, how to buy, what each case covers (<a href="LICENSING.md">LICENSING.md</a>)</summary>

**Credit.** Copy the line above as it is, and where the medium allows it, link to this repository and to the
[licence](https://creativecommons.org/licenses/by/4.0/). If you changed a picture, say so.

**Without credit.** One payment of 20 € covers every exercise of one version of this repository: the one that is current
when you buy it (for example 0.3), including exercises added to that version later, without a time limit, with
the recolourable layered WebP files. Later versions need a new licence.
There is no payment link yet: to buy it, contact me via my [contact form](https://www.robin-juengerich.com/#contact).

**Customisation.** Full access to the renders and the files they are made from, to make the exercises in your own
colours, poses, figure or look, is priced per project, by agreement. Ask via my
[contact form](https://www.robin-juengerich.com/#contact).

The details, and the draft of the commercial licence, are in [LICENSING.md](LICENSING.md).

</details>

<p align="center"><sub>© 2026 Robin Jüngerich · Exercise Animations · CC BY 4.0</sub></p>

---

<!-- api-costs:start -->
## API cost of the exercise library

<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/api-costs-dark.svg">
<img src="assets/api-costs-light.svg" alt="$3,968 of agent work at API list prices; still to come, estimated, + ~$4,400 at list prices (as of 2 Jan 2027)" width="100%">
</picture>
<!-- api-costs:end -->

<!-- library 0.3 -->
