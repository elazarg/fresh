# The counters on recorded ion-channel activity

Drummond et al. publish idealized binary state assignments from human muscle-type acetylcholine-receptor recordings in the presence of 30 μM acetylcholine. The short example comes from a cell-attached patch. The instrument recorded current and the authors identified opening and closing events by a 50% threshold crossing. They describe 10 kHz digital filtering and attenuation of brief events. The following calculations use the published assignments directly. The finite-record comparison uses both sides of the population region $1/4<z\le B$, where $B=(1-2r_1)/(3-4r_1)$ for the finite reversible continuous-time model at positive finite cadence. For the table $z=C_2/C_1$ and $r_1=C_1/N$ are estimates. [Experimental methods, figures 1 and 2](https://www.dacosta.net/uploads/2/2/9/8/22981138/drummond_et_al_-_2019.pdf)

The event file contains one marked segment [14.989211, 18.996373) seconds with 460 alternating transitions. The first transition opens the channel. The larger file contains 11,617 alternating open/closed dwells in one segment totaling 166.26899249 seconds. Its QuB-format dwell durations are in milliseconds. Both records were reconstructed as piecewise constant, right-continuous state histories over the full supplied segments. The analysis uses neither burst selection nor dead-time correction. Cadence is the interval between samples taken from that reconstructed trajectory. Phase zero starts at the left endpoint. Each filter starts empty. [Package time-unit documentation](https://cloud.r-project.org/web/packages/scbursts/refman/scbursts.html)

| File | Cadence (ms) | Phase (ms) | Samples | First count | Second count | Ratio | Ceiling | Position |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Short | 0.1 | 0 | 40,072 | 120 | 39 | .325000 | .332665 | Inside |
| Short | 0.1 | 0.05 | 40,072 | 113 | 36 | .318584 | .332704 | Inside |
| Short | 0.5 | 0 | 8,015 | 46 | 13 | .282609 | .332048 | Inside |
| Short | 0.5 | 0.25 | 8,014 | 41 | 9 | .219512 | .332189 | Below |
| Short | 1 | 0 | 4,008 | 29 | 5 | .172414 | .331710 | Below |
| Short | 1 | 0.5 | 4,007 | 37 | 8 | .216216 | .331256 | Below |
| Short | 2 | 0 | 2,004 | 15 | 2 | .133333 | .331653 | Below |
| Short | 2 | 1 | 2,004 | 24 | 9 | .375000 | .330629 | Above |
| Larger | 0.1 | 0 | 1,662,690 | 3,150 | 913 | .289841 | .332911 | Inside |
| Larger | 0.1 | 0.05 | 1,662,690 | 3,062 | 911 | .297518 | .332923 | Inside |
| Larger | 0.5 | 0 | 332,538 | 1,459 | 420 | .287868 | .332353 | Inside |
| Larger | 0.5 | 0.25 | 332,538 | 1,454 | 394 | .270977 | .332356 | Inside |
| Larger | 1 | 0 | 166,269 | 874 | 240 | .274600 | .332157 | Inside |
| Larger | 1 | 0.5 | 166,269 | 933 | 247 | .264737 | .332077 | Inside |
| Larger | 2 | 0 | 83,135 | 527 | 152 | .288425 | .331913 | Inside |
| Larger | 2 | 1 | 83,134 | 487 | 117 | .240246 | .332021 | Below |

On the larger recording, seven of eight empirical points are inside the population region and one is below its lower edge (2 ms cadence, 1 ms phase). All eight are below the upper ceiling. On the short recording, three points are inside, four are below and one is above. At 2 ms, a half-sample phase shift moves it from below to above, with only 12 second-stage trials in the latter measurement. The two phases use the same trajectory and their errors are dependent. These are descriptive count results on thresholded, bursting records. They establish feasibility of computing the observable from published measurements. Underlying detailed balance, time homogeneity, finite-record uncertainty for a general hidden process, detector memory and missed events remain unresolved for a physical interpretation of these signs.

## Reproduction

Download [example1_tac.evt](https://raw.githubusercontent.com/cran/scbursts/317ecb85745a2a6553057f2fa2779946fc24c619/inst/extdata/example1_tac.evt) and [example2.dwt](https://raw.githubusercontent.com/cran/scbursts/317ecb85745a2a6553057f2fa2779946fc24c619/inst/extdata/example2.dwt). The source revision is the CRAN mirror of scbursts 1.6. Their Git blob IDs are respectively `57ed21d1ca257311edba68dcf2c9de11cc0cd7b8` and `1f40c2d73fc3e962644f61c184c831b24d4a071f`. Preserve original line endings. The [script](check_debiaser_recordings.py) checks both hashes and runs without third-party libraries.

```sh
python3 -B complexity/algorithm-first/off-contract/check_debiaser_recordings.py example1_tac.evt example2.dwt
```
