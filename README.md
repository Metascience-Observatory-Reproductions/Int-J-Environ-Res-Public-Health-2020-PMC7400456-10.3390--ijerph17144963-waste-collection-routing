# Reproducing data in "Optimization of Vehicle Routing for Waste Collection and Transportation" with a random number generator

**Summary**

- 87 cells of Table 9 equal a standard generator's output at their printed two decimals: all 30 "Amount of Waste (kg)" values, 28 of 31 "X Coordinate" values and 29 of 31 "Y Coordinate" values.
- The recipe is MATLAB's default Mersenne Twister (seed 5489): `500 + 500*rand` for waste, `5*rand(32,2)` for coordinates.
- The paper presents Table 9 as case data ("the case data about waste cited from (Zhang, Ma, Lei and Fu, 2019) are used"). It says only the priority column was "defined randomly". It does not say the other columns were generated.
- Five coordinate cells and the Priority column do not reproduce (see "Not explained"). An earlier paper by the same first author prints the same 30 coordinate pairs and the same waste amounts multiplied by 0.6.

## Paper

Hailin Wu, Fengming Tao, Bo Yang. "Optimization of Vehicle Routing for Waste Collection and Transportation." *International Journal of Environmental Research and Public Health* 2020, 17(14), 4963. [doi:10.3390/ijerph17144963](https://doi.org/10.3390/ijerph17144963) · [Europe PMC](https://europepmc.org/article/PMC/PMC7400456).

## Table

Table 9, "Information about the disposal center and waste bins.", lists a disposal center and 30 waste bins with columns Point, X Coordinate, Y Coordinate, Amount of Waste (kg) and Priority. The text says (section 5.2.1, Experimental Design):

- "In order to verify the PCGVRP model, the case data about waste cited from (Zhang, Ma, Lei and Fu, 2019) are used."
- "The priority of waste bins is defined randomly."
- "Table 9 gives the detail information of the data including locations, amount of waste and priority of waste bins."

The Abstract says "a case using data about waste collection and transportation is employed to verify the PCGVRP model"; the Conclusions (section 6) say "recent and real data can be used to obtain more realistic and reliable conclusions". There is no data availability statement or supplement. The cited source was not consulted (see "Open checks").

## Finding

The coordinates and waste amounts equal the output of this MATLAB code, run in a fresh session:

```matlab
rng('default')                      % Mersenne Twister, seed 5489
rand(2710,1);                       % 2,710 earlier draws
waste = 500 + 500*rand(30,1);       % "Amount of Waste (kg)", points 1-30
rand(8398-2740,1);                  % 5,658 draws not accounted for
xy = 5*rand(32,2);                  % column 1 "X Coordinate", column 2 "Y Coordinate"
% X(row) = xy(slot(row),1), Y(row) = xy(slot(row),2); slot(row) is listed below
```

- **Waste amounts.** Uniform on [500, 1000), one draw per bin in table order (points 1 to 30).
- **Coordinates.** Uniform on [0, 5). One 32-draw block for X and the next 32 draws for Y. Points 1-3 and 4-18 and 20-30 sit in consecutive slots in table order, with two exceptions: point 19 `(0.3, 0.54)` sits between points 3 and 4 and the Disposal Center `(4.8, 4.74)` sits in the slot where point 19 would be. X and Y of both rows agree on this placement.
- **Rounding.** Published values equal the generated number rounded to two decimals, trailing zeros dropped (772.5, 3.6). No derived columns are involved.
- The paper does not say the location or waste values were simulated, and names no generator.

`python replay.py` regenerates the values with NumPy only, writes `compare.csv` and ends with:

```
87 of 87 claimed cells reproduced (5 listed cells not reproduced).
```

`octave --no-gui --quiet replay.m` (or MATLAB) ends with `87 of 87 claimed cells reproduced in MATLAB/Octave.`

## Published vs generated values

Table 9 with the paper's column names; "generated" is the script's output rounded to two decimals, in **bold** where it differs from the published value. `compare.csv` has the unrounded values and differences.

<table>
  <thead>
    <tr>
      <th rowspan="2">Point</th>
      <th colspan="2">X Coordinate</th>
      <th colspan="2">Y Coordinate</th>
      <th colspan="2">Amount of Waste (kg)</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="center">Disposal Center</td><td align="right">4.8</td><td align="right">4.8</td><td align="right">4.74</td><td align="right">4.74</td><td align="right">—</td><td align="right">—</td></tr>
    <tr><td align="center">1</td><td align="right">0.98</td><td align="right">0.98</td><td align="right">0.08</td><td align="right">0.08</td><td align="right">626.87</td><td align="right">626.87</td></tr>
    <tr><td align="center">2</td><td align="right">3.6</td><td align="right">3.6</td><td align="right">1.05</td><td align="right">1.05</td><td align="right">566.31</td><td align="right">566.31</td></tr>
    <tr><td align="center">3</td><td align="right">3.35</td><td align="right">3.35</td><td align="right">2.68</td><td align="right">2.68</td><td align="right">772.5</td><td align="right">772.5</td></tr>
    <tr><td align="center">4</td><td align="right">1.92</td><td align="right">1.92</td><td align="right">4.27</td><td align="right">4.27</td><td align="right">913.9</td><td align="right">913.9</td></tr>
    <tr><td align="center">5</td><td align="right">2.46</td><td align="right">2.46</td><td align="right">4.55</td><td align="right">4.55</td><td align="right">918.5</td><td align="right">918.5</td></tr>
    <tr><td align="center">6</td><td align="right">3.87</td><td align="right">3.87</td><td align="right">1.67</td><td align="right">1.67</td><td align="right">916.67</td><td align="right">916.67</td></tr>
    <tr><td align="center">7</td><td align="right">0.74</td><td align="right">0.74</td><td align="right">2.35</td><td align="right">2.35</td><td align="right">601.86</td><td align="right">601.86</td></tr>
    <tr><td align="center">8</td><td align="right">2.43</td><td align="right">2.43</td><td align="right">0.01</td><td align="right">0.01</td><td align="right">772.21</td><td align="right">772.21</td></tr>
    <tr><td align="center">9</td><td align="right">0.36</td><td align="right">0.36</td><td align="right">1.55</td><td align="right">1.55</td><td align="right">937.47</td><td align="right">937.47</td></tr>
    <tr><td align="center">10</td><td align="right">3.94</td><td align="right">3.94</td><td align="right">2.43</td><td align="right">2.43</td><td align="right">560.5</td><td align="right">560.5</td></tr>
    <tr><td align="center">11</td><td align="right">1.97</td><td align="right">1.97</td><td align="right">1.31</td><td align="right">1.31</td><td align="right">928.18</td><td align="right">928.18</td></tr>
    <tr><td align="center">12</td><td align="right">1.18</td><td align="right">1.18</td><td align="right">3.42</td><td align="right">3.42</td><td align="right">949.89</td><td align="right">949.89</td></tr>
    <tr><td align="center">13</td><td align="right">0.4</td><td align="right">0.4</td><td align="right">4.56</td><td align="right">4.56</td><td align="right">608.93</td><td align="right">608.93</td></tr>
    <tr><td align="center">14</td><td align="right">0.4</td><td align="right">0.4</td><td align="right">2.85</td><td align="right">2.85</td><td align="right">538.49</td><td align="right">538.49</td></tr>
    <tr><td align="center">15</td><td align="right">4.64</td><td align="right">4.64</td><td align="right">1.33</td><td align="right">1.33</td><td align="right">737.11</td><td align="right">737.11</td></tr>
    <tr><td align="center">16</td><td align="right">1.02</td><td align="right">1.02</td><td align="right">4.64</td><td align="right">4.64</td><td align="right">917.51</td><td align="right">917.51</td></tr>
    <tr><td align="center">17</td><td align="right">4.78</td><td align="right">4.78</td><td align="right">0.32</td><td align="right">0.32</td><td align="right">734.7</td><td align="right">734.7</td></tr>
    <tr><td align="center">18</td><td align="right">1.7</td><td align="right">1.7</td><td align="right">3.13</td><td align="right">3.13</td><td align="right">706.88</td><td align="right">706.88</td></tr>
    <tr><td align="center">19</td><td align="right">0.3</td><td align="right">0.3</td><td align="right">0.54</td><td align="right">0.54</td><td align="right">751.37</td><td align="right">751.37</td></tr>
    <tr><td align="center">20</td><td align="right">1.72</td><td align="right">1.72</td><td align="right">2.58</td><td align="right">2.58</td><td align="right">562.72</td><td align="right">562.72</td></tr>
    <tr><td align="center">21</td><td align="right">3.02</td><td align="right"><b>0.32</b></td><td align="right">4.78</td><td align="right">4.78</td><td align="right">566.14</td><td align="right">566.14</td></tr>
    <tr><td align="center">22</td><td align="right">3.06</td><td align="right">3.06</td><td align="right">1.36</td><td align="right">1.36</td><td align="right">935.24</td><td align="right">935.24</td></tr>
    <tr><td align="center">23</td><td align="right">2.78</td><td align="right">2.78</td><td align="right">2.63</td><td align="right">2.63</td><td align="right">801.48</td><td align="right">801.48</td></tr>
    <tr><td align="center">24</td><td align="right">2.73</td><td align="right"><b>4.53</b></td><td align="right">3.56</td><td align="right"><b>4.56</b></td><td align="right">632.65</td><td align="right">632.65</td></tr>
    <tr><td align="center">25</td><td align="right">1.01</td><td align="right">1.01</td><td align="right">1.07</td><td align="right">1.07</td><td align="right">932.4</td><td align="right">932.4</td></tr>
    <tr><td align="center">26</td><td align="right">3.94</td><td align="right">3.94</td><td align="right">4.13</td><td align="right">4.13</td><td align="right">529.05</td><td align="right">529.05</td></tr>
    <tr><td align="center">27</td><td align="right">1.74</td><td align="right">1.74</td><td align="right">0.69</td><td align="right">0.69</td><td align="right">728.88</td><td align="right">728.88</td></tr>
    <tr><td align="center">28</td><td align="right">4.86</td><td align="right">4.86</td><td align="right">2.19</td><td align="right">2.19</td><td align="right">861.1</td><td align="right">861.1</td></tr>
    <tr><td align="center">29</td><td align="right">0.58</td><td align="right"><b>4.18</b></td><td align="right">3.88</td><td align="right"><b>4.38</b></td><td align="right">669.5</td><td align="right">669.5</td></tr>
    <tr><td align="center">30</td><td align="right">3.56</td><td align="right">3.56</td><td align="right">3.52</td><td align="right">3.52</td><td align="right">700.61</td><td align="right">700.61</td></tr>
  </tbody>
</table>


## Supporting observations (`python checks.py`)

1. **Ranges.** Waste amounts run from 529.05 to 949.89, coordinates from 0.01 to 4.86, inside the generated ranges [500, 1000) and [0, 5).
2. **Priority.** 10 bins are "High" and 20 "General". Among the first 200,000 draws of the seed-5489 stream, no 30-draw window separates the High from the General bins by a single threshold, in table order.
3. **Stream positions.** Waste draws are 2,711-2,740 and X draws 8,399-8,430 (1-based, as MATLAB indexes); Y draws are 32 later. Both coordinate blocks use the same row order.
4. **The paper's own results use these coordinates.** Tables 12 and 13 give collection times. With the printed coordinates, time at a stop equals 10/3 minutes per coordinate unit times the distance travelled, plus 5 minutes per earlier stop (Table 10 gives t = 5 min, v = 30 km/h). This reproduces 16 of 19 published times at two decimals, and a 17th within 0.01. Using the unrounded generated coordinates instead reproduces only 8 of 19. This is consistent with the routing results having been computed from the printed, rounded coordinates.
5. **Earlier version.** Table 6 of Wu, Tao, Qiao and Zhang, "A Chance-Constrained Vehicle Routing Problem for Wet Waste Collection and Transportation Considering Carbon Emissions", *Int. J. Environ. Res. Public Health* 2020, 17(2), 458 (published 10 January 2020), prints the same X and Y coordinates for all 30 points (30 of 30), with a different depot, `(2.3, 2.12)`. Its waste amounts equal 0.6 times this paper's printed amounts, to three decimals, for 30 of 30 points (0.6 times the unrounded draws matches only 5 of 30). It says: "The distribution data of a vehicle routing problem concerning waste collection and transportation, which is referred from [50], is used to verify the CCLCVRP model" and "the waste amount in original data is processed by multiplied by 60%". Its reference 50 is Zhang, Ma, Lei and Fu (2019), the source named here.

## Not explained

- **Five coordinate cells.** Point 21 X (published 3.02, slot gives 0.32), point 24 X (2.73, 4.53) and Y (3.56, 4.56), point 29 X (0.58, 4.18) and Y (3.88, 4.38). Four of the five published values (3.02, 2.73, 0.58, 3.88) appear nowhere in the 64-draw coordinate window; 3.56 appears once, at the X slot of point 30. The published point 24 Y is 1.00 below the draw in its slot and point 29 Y is 0.50 below. The same five values appear in the earlier paper's table.
- **Slot order.** Why point 19 and the Disposal Center are exchanged relative to the stream order, and what the unused last slot of each block (draws 8,430 and 8,462, 1-based) was for.
- **Priority.** The only column the paper says is random; not reproduced by the seed-5489 stream under the test in observation 2. Other seeds and generators were not searched for this column.
- **Stream gaps.** The 2,710 draws before the waste block, and the 5,658 draws between the waste and coordinate blocks. What they were used for is unknown.
- **Collection times.** Three of 19 published times differ from the distance model: Table 13 route {0,26,18,13,0}, bin 26 (3.52 published, 3.515 modelled); Table 12 route {0,8,4,12,0}, bin 4 (29.03 vs 36.94); Table 12 route {0,3,2,0}, bin 2 (28.62 vs 18.89, and 28.62 is also printed for bin 10 of another route). Table 12's route 1 is printed as "{6,24,9,021,24,9,0}" and was not checked. The route lists were transcribed by hand from the tables.

## Open checks

- Obtain Zhang, Ma, Lei and Fu (2019), *J. Syst. Manag.* 28, 545-551, and compare its case data with Table 9. Whether that source contains these values is not known.
- Ask the authors how the locations and waste amounts were obtained and why five coordinate cells differ from the stream.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

- Related flagged paper (no reproduction repo yet): Wu H., Tao F., Qiao Q., Zhang M. "A Chance-Constrained Vehicle Routing Problem for Wet Waste Collection and Transportation Considering Carbon Emissions", *Int. J. Environ. Res. Public Health* 2020, 17(2), 458, [doi:10.3390/ijerph17020458](https://doi.org/10.3390/ijerph17020458); shared authors Hailin Wu and Fengming Tao (same affiliation, College of Mechanical Engineering / School of Management Science and Real Estate, Chongqing University). Its Table 6 has the same 30 coordinate pairs and waste amounts equal to 0.6 times those of Table 9, and the screen matched the same stream positions in it (its waste block only approximately, because of the 0.6 factor).

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- `numpy.random.RandomState(5489).random_sample()` and MATLAB's `rand` after `rng('default')` give the same doubles. Stream positions in `replay.py` are 0-based: waste draws 2710-2739, X draws 8398-8429 (slots 0-31), Y draws 8430-8461.
- The slot map is `SLOT` in `replay.py`: points 1-3 use slots 0-2, point 19 slot 3, points 4-18 slots 4-18, the Disposal Center slot 19, points 20-30 slots 20-30.
- Octave reproduces MATLAB's stream only after loading the 625-word state in `mt19937_seed5489_state.txt`.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 9, column 'Amount of Waste (kg)' | `np.random.seed(5489)`, then `500 + 500 * np.random.random_sample(2740)` | `rng('default')`, then `500 + 500 * rand(2740, 1)` | 2710–2739 | 30 of 30 |
| F1B2 | Table 9, column 'X Coordinate' | `np.random.seed(5489)`, then `0 + 5 * np.random.random_sample(8419)` | `rng('default')`, then `0 + 5 * rand(8419, 1)` | 8402–8418 | 16 of 16 |
| F1B3 | Table 9, column 'Y Coordinate' | `np.random.seed(5489)`, then `0 + 5 * np.random.random_sample(8449)` | `rng('default')`, then `0 + 5 * rand(8449, 1)` | 8434–8448 | 15 of 15 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table9.csv` | Table 9 as printed, with the paper's column names |
| `replay.py` | regenerates the cells with NumPy, writes `compare.csv`, exits non-zero on any claimed mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe for MATLAB and GNU Octave |
| `checks.py` | consistency checks that need no generator, plus the stream checks above |
| `compare.csv` | published, generated and difference for every cell |
| `earlier_ijerph17020458_table6.csv` | Table 6 of the earlier paper, used by `checks.py` |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This research is supported by the Natural Science Foundation Project of Chongqing (cstc2019jcyj-msxmX0100), Science and Technology Research Project of Chongqing Municipal Education Commission (KJQN201804005) and Key Scientific Research Project of Chongqing Radio and TV University (ZD2017-04)."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
