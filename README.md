<p align="center">
  <img src="logo.png" alt="RivaPlan logo" width="140">
</p>

<h1 align="center">RivaPlan</h1>

<p align="center"><strong>An open-source QGIS Processing toolbox for river planform morphology analysis</strong></p>

<p align="center">
  <a href="https://plugins.qgis.org/plugins/Planform_Morphology/">QGIS Plugin Repository</a> ·
  <a href="docs/README.md">Documentation</a> ·
  <a href="sample_data/">Sample data</a> ·
  <a href="https://github.com/Rohit-Sharma-21/RivaPlan/issues">Report an issue</a>
</p>

> **Development status:** Experimental. Version **2.2.0** introduces connectivity-aware centerline extraction and automated migration quality control and reconstruction. All 23 defined Windows regression checks passed on 9 December 2026; all 22 portable Ubuntu CI regression checks also passed. The version available in the QGIS Plugin Repository may differ from the latest GitHub source. Consult the [official plugin listing](https://plugins.qgis.org/plugins/Planform_Morphology/) for the currently approved version.

## About RivaPlan

**RivaPlan** is a Python/PyQGIS plugin that provides seven Processing tools for post-digitization river planform analysis. It generates a representative centerline from two opposing continuous banklines and measures river width, centerline and bankline displacement, sinuosity, and local curvature. An additional tool reverses line vertex order when a user needs to correct the direction of an input line.

The tools are intended primarily for **river-reach and outer-corridor analyses**. For braided or multithread rivers, two outer banklines may enclose internal bars and secondary threads; the generated centerline characterizes the overall corridor, **not** the individual threads.

## RivaPlan in QGIS

<p align="center">
  <img src="docs/images/introduce_rivaplan.png" alt="RivaPlan Processing Toolbox containing seven algorithms" width="850">
</p>

## Seven Processing tools

| Tool | Purpose | Documentation |
|---|---|---|
| **Bank lines to centerline** | Build one centerline from paired banklines using a filtered Voronoi graph, connectivity-aware terminal selection and Dijkstra shortest path. | [Inputs, advanced parameters and output](docs/centerline.md) |
| **Reverse Line Direction** | Reverse line vertex order while retaining geometry and attributes; does not determine flow direction. | [Inputs and output](docs/reverse_line_direction.md) |
| **River Width** | Measure channel widths along perpendicular transects and flag unresolved intersections. | [Inputs, search settings and output](docs/width.md) |
| **Centerline shifting** | Measure old-to-new centerline displacement using the newer centerline as the chainage reference and provide raw perpendicular and QC-processed displacement outputs. | [Inputs, QC and output](docs/centerline_shifting.md) |
| **Bankline Shifting** | Quantify bank displacement, downstream-relative direction, inward/outward adjustment, with raw perpendicular and QC-processed outputs. | [Inputs, QC and output](docs/bankline_shifting.md) |
| **Line sinuosity** | Measure centerline-length/chord ratios using fixed segments or sliding windows. | [Modes, parameters and output](docs/sinuosity.md) |
| **Local Curvature** | Estimate curvature using angle-gradient, three-point circumcircle or both methods. | [Methods, sampling and output](docs/curvature.md) |

Each linked guide includes a tool-interface screenshot, input/output explanations, parameter descriptions and an example result. The v2.2.0 changes are summarized below and in the [changelog](CHANGELOG.md).

## What is new in v2.2.0

- **Centerline generation:** selects distinct terminal nodes within the same connected component of the filtered Voronoi graph, with automatic or user-defined terminal snapping limits. This reduces endpoint-selection failures without artificially bridging disconnected components.
- **Migration analysis:** preserves the original perpendicular displacement measurements and provides a separate processed output. Flagged measurements may undergo local perpendicular reconstruction followed, where appropriate, by proportional reconstruction between reliable anchors.
- **Quality control:** processed records include `PASS`, `WARNING` or `REVIEW` status and the reconstruction method (`ORIGINAL`, `WINDOW` or `PROPORTIONAL`). Raw records retain missing or ambiguous measurements with NULL displacement. Processed outputs retain measurable records at their reference chainages.
- **Sample data:** adds ten natural river reaches and repeated bankline delineations from three independent operators.

## Installation

### From the QGIS Plugin Repository

1. Open QGIS and choose **Plugins → Manage and Install Plugins**.
2. Open **Settings** and enable **Show also experimental plugins**.
3. Search for **RivaPlan** and install the available approved version.
4. Open **Processing → Toolbox** and expand the **RivaPlan** provider.

### From the GitHub source code (for development/testing)

1. Download or clone this repository.
2. Copy the plugin package files into a folder named **`Planform_Morphology`** under your active QGIS profile's `python/plugins/` directory. The package folder must contain `__init__.py`, `metadata.txt`, `main.py`, `provider.py`, and the algorithm modules.
3. Restart QGIS, enable **RivaPlan** in the Plugin Manager, and open the Processing Toolbox.

Do **not** copy the entire Git repository (including `.git`, `docs` and `tests`) as an additional nested folder inside the plugin package. For an official release, use the ZIP provided via the QGIS repository.

## System requirements

- **QGIS:** metadata declares a minimum version of **3.28**; this is a declared requirement, **not a verified compatibility guarantee**.
- **Processing framework:** enabled in QGIS; uses QGIS Processing and PyQGIS.
- **Operating system:** v2.2.0 tested on Windows and Ubuntu 24.04 (GitHub Actions). macOS and a full cross-version compatibility matrix have not been independently validated.
- **Coordinate systems:** use a suitable **projected working CRS with metre units** for distance-based measurements. The centerline algorithm rejects geographic and non-metre working CRSs.

The v2.2.0 Windows regression tests were conducted using **QGIS 3.40.13-Bratislava**. The Ubuntu CI environment used **QGIS 3.34.4-Prizren and Python 3.12.3**. The previously recorded Windows environment used Python 3.12.12, GDAL 3.12.0 and GEOS 3.13.1; these dependency versions should be reconfirmed for the final release. These are test-environment versions, not minimum dependencies. No additional third-party Python packages are required by the plugin source beyond the QGIS environment and Python standard library.

## Quick start: from banklines to a centerline and width measurements

1. Open QGIS and load the **left-bank** and **right-bank** vector layers for the **same river reach**. Example data are described under [`sample_data/`](sample_data/); check the dataset README before selecting files.
2. Verify that each bank is one continuous, valid, nonintersecting line feature and that their endpoints bound the intended river corridor. Choose an appropriate projected CRS in metres.
3. Open **Processing Toolbox → RivaPlan → Bank lines to centerline** and select the two bank layers.
4. Expand **Advanced Parameters**. The **Bankline densification interval** defaults to **5 m**; **Bank-exclusion buffer distance** defaults to **0.50 m**. For narrow or highly sinuous channels, a smaller positive exclusion distance may preserve Voronoi connections, but inspect the result and processing log. The maximum terminal snapping distance defaults to 0 (automatic local limits); positive values specify a maximum distance in metres. Set the output location and run.
5. Inspect the resulting centerline against the riverbanks. Review any processing warnings, including centerline/bank crossing or outside-corridor diagnostics. Confirm upstream/downstream direction; use **Reverse Line Direction** if vertex order must be reversed.
6. Open **River Width**, choose the same left and right banks plus the generated centerline, select a suitable chainage interval and create width transects. Check flagged or missing widths before analysis.
7. If historical data are available, run **Centerline shifting** or **Bankline Shifting** using correctly matched time periods. Compare the raw and processed outputs by `Chainage`, prioritize remaining `REVIEW` and missing raw measurements for inspection, and interpret `WARNING` records in context. GeoPackage is recommended for preserving field names and QC text. For sinuosity and curvature, use the centerline directly.

Detailed explanations, field definitions and advanced settings are in the [tool documentation](docs/README.md).

## Screenshots and example outputs

### Centerline generation

<p align="center"><img src="docs/images/generated_centerline.png" alt="Example generated river centerline" width="850"></p>

### Reverse Line Direction

<p align="center"><img src="docs/images/reverse_centerline_output.png" alt="Line-direction reversal example" width="850"></p>

The reversal changes vertex order, **not** the line shape or thickness. Direction arrows in the visualization indicate the stored vertex order, not necessarily water flow direction.

### River Width

<p align="center"><img src="docs/images/width_lines_output.png" alt="Width-transect output" width="850"></p>

### Centerline shifting

<p align="center"><img src="docs/images/centerline_shifting_output.png" alt="Centerline displacement example" width="850"></p>

### Bankline Shifting

<p align="center"><img src="docs/images/bankline_shifting_outputs.png" alt="Bankline displacement example" width="850"></p>

### Line sinuosity

<p align="center"><img src="docs/images/sinuosity_outputs.png" alt="Sinuosity analysis output" width="850"></p>

### Local Curvature

<p align="center"><img src="docs/images/curvature_outputs.png" alt="Local curvature analysis output" width="850"></p>

The corresponding **interface screenshots**, including advanced settings, are provided in the individual [tool guides](docs/README.md). Example images illustrate the tools; older migration screenshots may show the original perpendicular output rather than the new processed output.

## Input preparation and quality control

- **Centerline inputs:** each bank layer must contain exactly one continuous line feature; boundaries must be distinct and nonintersecting, with end caps able to form a valid polygon. The algorithm represents a single analysis corridor, not a complete branching river network.
- **CRS:** use a projected working CRS in **metres**. Avoid running distance calculations directly in latitude/longitude.
- **Reference direction:** left/right displacement signs assume a consistently oriented downstream reference line. Verify flow direction independently; Reverse Line Direction does not infer downstream.
- **Ambiguous intersections:** width and migration measures can be affected by very sharp bends, multiple crossings or incomplete boundaries. Review `NO_WIDTH` and migration QC indicators rather than automatically treating all outputs as reliable.
- **Migration QC:** contextual flags such as `SHARP_BEND`, `SHIFT_SPIKE` and irregular longitudinal progression identify measurements meriting inspection. Transect intersections also trigger geometric checks. Initial flags do not modify the raw output or independently prove a measurement incorrect.
- **Reconstruction:** local perpendicular reconstruction uses a direction chord extending half the sampling interval on either side of the reference chainage. Proportional reconstruction uses reliable bounding anchors where appropriate. Reconstructed vectors need not be perpendicular and do not represent verified physical migration trajectories.
- **Final interpretation:** `PASS` indicates no detected final issue, `WARNING` indicates contextual concerns without detected hard geometric conflicts, and `REVIEW` indicates remaining geometric concerns. A `PASS` status does not establish independent accuracy. Bankline inward/outward status describes geometric adjustment, **not** directly verified erosion or deposition.

## Sample datasets

The [`sample_data/input/`](sample_data/input/) directory organizes the natural and synthetic input geometries used for testing and illustration of RivaPlan.

| Dataset folder | Description |
|---|---|
| [`Historical_Riverbanklines/`](sample_data/input/Historical_Riverbanklines/) | Ghaghara and Rapti river datasets for 1989 and 2025. |
| [`Synthetic_Channels/`](sample_data/input/Synthetic_Channels/) | Nine synthetic configurations (S01–S09) spanning straight and meandering channels and constant, gradual and abrupt width variations; known reference centerlines and bankline/polygon geometries where supplied. |
| [`Extended_Natural_Riverbanklines/`](sample_data/input/Extended_Natural_Riverbanklines/) | Ten additional natural river reaches representing diverse channel morphologies; GeoPackage inputs are organized under `GPKG_Files/`. |
| [`Multiple_Operators/`](sample_data/input/Multiple_Operators/) | Repeated manual bankline delineations for Ghaghara and Rapti using Landsat 9 and Sentinel-2 imagery, organized into `operator_01/`, `operator_02/` and `operator_03/`. The experimental design comprises five repeated delineations per bank for each operator–river–sensor combination (120 banklines). |

The sample data provide input geometries for tool evaluation and selected validation exercises, rather than a complete archive of all intermediate outputs or manuscript-analysis scripts. Check the dataset documentation, layer CRS and geometry before use. Synthetic generating centerlines are known geometric references; natural geometric centerlines are not independently surveyed flow paths. See [RIGHTS.md](RIGHTS.md) for licensing and third-party data considerations.

## Known limitations and development status

RivaPlan is currently **experimental**. In particular:

- The centerline tool expects **two continuous bank boundaries** for **one corridor**; it does not automatically delineate complex networks, internal braid threads, islands or branching connectivity.
- A successful centerline depends on input geometry and on a sufficiently connected, bank-filtered Voronoi network. Narrow or tightly curving reaches can require parameter tuning and manual output checks; some inputs may not yield a connected route. Connectivity-aware terminal selection cannot resolve genuine fragmentation of the graph.
- Processing time and memory requirements increase with bankline length, vertex density, densification and geometric complexity. **No validated maximum number of vertices, maximum reach length or maximum network size has been established.**
- Displacement, width and curvature calculations are geometry- and sampling-dependent. QC flags and reconstructed measurements require appropriate expert interpretation; substantial channel reorganization can prevent meaningful longitudinal correspondence. Geometric bank changes do not independently establish sediment erosion/accretion.
- Compatibility with every QGIS release and operating system has not been established. Further real-world and synthetic case testing is ongoing.

## Testing and reproducibility

On 9 December 2026, **RivaPlan v2.2.0 passed all 23 defined regression checks** in Windows using QGIS 3.40.13-Bratislava, with no failed or skipped tests. All seven algorithms were executed through the installed plugin provider.

| Test scope | Passed |
|---|---:|
| Plugin registration and synthetic functionality checks, including invalid-bank rejection | 13/13 |
| Historical natural-channel centerline extraction | 4/4 |
| Reproduction of recorded migration QC and reconstruction counts | 6/6 |
| **Total** | **23/23** |

The historical centerline checks included Reach 07 and three Ghaghara Sentinel-2 operator-reference configurations. Connectivity-aware terminal selection adjusted the end node in the three operator-reference cases. The migration tests reproduced dataset-wise baseline counts for all six Ghaghara and Rapti migration datasets (2,367 sampled chainages and 2,331 valid measurements). These checks verify the recorded counts, not feature-by-feature numerical equivalence or independent displacement accuracy.

### Portable automated regression tests (Ubuntu)

**22/22 portable regression checks passed** on Ubuntu 24.04 using QGIS 3.34.4-Prizren and Python 3.12.3 ([GitHub Actions](https://github.com/Rohit-Sharma-21/RivaPlan/actions), commit `cf6983f`).

| Test suite | Passed |
|---|---:|
| `run_smoke_tests.py` | 5/5 |
| `run_additional_tests.py` | 4/4 |
| `run_generation_qc_tests.py` | 3/3 |
| `run_remaining_qc_tests.py` | 4/4 |
| `run_v220_tests.py` | 6/6 |
| **Total** | **22/22** |

The portable suite uses synthetic geometries and includes six new v2.2.0 checks. It is distinct from the 23-check Windows suite, which also uses local manuscript-specific datasets. See [`tests/`](tests/) and [the workflow](.github/workflows/tests.yml) for repository-based tests. The preceding v2.1.1 release passed 16 standalone Windows regression checks and an Ubuntu GitHub Actions run. Exhaustive code coverage, maximum supported dataset size and universal QGIS version compatibility are not claimed.

For bugs, enhancement requests or reproducibility questions, please [open a GitHub issue](https://github.com/Rohit-Sharma-21/RivaPlan/issues) and include the QGIS version, CRS, algorithm settings, processing log and a small reproducible input dataset when possible.

## Documentation, license and citation

- [Documentation index and seven tool guides](docs/README.md)
- [Sample data](sample_data/)
- [Changelog](CHANGELOG.md)
- [License](LICENSE)
- [Citation metadata](CITATION.cff)
- [Official QGIS plugin listing](https://plugins.qgis.org/plugins/Planform_Morphology/)

**Developer:** Rohit Sharma · **Contact:** r_sharma@ce.iitr.ac.in

**Research supervision and methodological contributions:** Prof. Zulfequar Ahmad and Prof. Rahul Dev Garg.
