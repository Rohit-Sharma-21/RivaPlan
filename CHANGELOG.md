# Changelog

Notable RivaPlan changes are recorded by version. Version numbers follow the `MAJOR.MINOR.PATCH` convention. RivaPlan remains an experimental QGIS Processing plugin.

## [2.2.0] - Pending publication

### Centerline connectivity

- Added connectivity-aware terminal-node selection: distinct nodes near the end-cap midpoints must belong to the same connected Voronoi graph component. The selection minimizes combined snapping distance among eligible pairs, subject to local search and visibility constraints.
- Added automatic or user-defined maximum terminal snapping distance (0 = automatic), with processing diagnostics for connected components and terminal adjustments.
- Retained adjustable bankline densification (default 5 m) and bank-exclusion buffer distance (default 0.50 m). Disconnected graph components are not artificially bridged.

### Migration quality control and reconstruction

- Added separate raw perpendicular and processed displacement outputs for both centerline and bankline shifting. Raw measurements, including missing or ambiguous records with NULL displacement, remain available for inspection.
- Added transect-intersection checks and conditional two-stage reconstruction: local perpendicular reconstruction followed, where appropriate, by proportional reconstruction between reliable anchors.
- Added final processed QC classifications (`PASS`, `WARNING`, `REVIEW`) and reconstruction-method attributes (`ORIGINAL`, `WINDOW`, `PROPORTIONAL`). Retained adjustable sharp-bend, shift-spike and longitudinal progression thresholds.
- Retained downstream-relative displacement conventions and inward/outward bank adjustment. Proportional vectors represent geometric correspondence, not necessarily perpendicular displacement or physical migration trajectories.

### Sample data and documentation

- Reorganized the historical Ghaghara and Rapti inputs under `sample_data/input/Historical_Riverbanklines/` and retained the nine synthetic channel configurations under `Synthetic_Channels/`.
- Added `Extended_Natural_Riverbanklines/` for ten additional natural reaches and `Multiple_Operators/` for repeated bankline delineations by three operators using Landsat 9 and Sentinel-2 imagery.
- Updated software version metadata and the main README to describe the new functionality, dataset organization and verification scope.

### Verification

- **23/23 defined regression checks passed** on Windows using QGIS 3.40.13-Bratislava on 9 December 2026 (0 failures, 0 skipped). All seven algorithms were tested through the installed plugin provider.
- Four historical natural-channel centerline checks passed. Connectivity-aware terminal selection adjusted the end node for three Ghaghara Sentinel-2 reference configurations.
- All six manuscript migration datasets reproduced the recorded QC and reconstruction baseline counts (2,367 sampled chainages; 2,331 valid measurements).
- Expanded the portable regression suite from 16 to 22 checks; **22/22 passed** on Ubuntu 24.04 using QGIS 3.34.4-Prizren and Python 3.12.3 (GitHub Actions, commit `cf6983f`).
- These checks do not establish feature-by-feature equivalence, exhaustive code coverage or independent positional accuracy. Compatibility with the declared minimum QGIS version of 3.28 remains unverified.

**Scope:** v2.2.0 updates centerline generation and the two migration tools. The other four Processing algorithms are retained. RivaPlan remains experimental and represents a single channel corridor rather than individual branching flow threads.

## [2.1.1] - 2026-11-12

### Focused centerline-generation update

- Made the **bank-exclusion buffer distance** user-adjustable in **Bank lines to centerline** (default: **0.50 m**). Reducing this distance may retain additional Voronoi connections in narrow or geometrically complex corridors; it does not guarantee a successful route for every input.
- Refined centerline processing by clipping the Voronoi linework to the channel polygon before segment cleaning and filtering, then tracing a continuous route directly through the retained graph using Dijkstra's algorithm.
- Added diagnostic processing-log checks for whether the generated centerline remains within the channel polygon and crosses either input bankline.
- Improved the centerline tool's advanced-parameter descriptions and processing feedback.

### Documentation and reproducibility

- Expanded the GitHub documentation for all seven existing tools, including interface screenshots, input/output descriptions, advanced settings, quick-start guidance, and known limitations.
- Organized example input datasets for the Ghaghara and Rapti Rivers (1989 and 2025) and nine synthetic channel configurations (S01–S09), with banklines, reference centerlines, and channel polygons where supplied.
- Re-ran the existing standalone regression suite after the centerline-script change: **16/16 checks passed on Windows**. The adjustable-buffer behavior was also checked interactively in QGIS. These results do not establish a maximum supported dataset size or complete compatibility across QGIS versions.

**Scope:** v2.1.1 is a targeted maintenance update to the centerline-generation tool plus documentation and sample data. The other six analysis algorithms are not claimed to have undergone new methodological changes in this release.

## [2.1.0] - 2026-11-11

### Major seven-tool and quality-control update

- Added **Reverse Line Direction**, expanding the plugin from six to **seven** Processing tools.
- Improved **Bank lines to centerline** with more robust cross-bank end-cap selection, input-geometry validation, adjustable bankline densification (**5 m default**), and per-stage timing logs.
- Improved **River Width** through configurable transect search distances and more reliable opposing-bank intersection selection, with status reporting for unresolved measurements.
- Revised **Centerline shifting** and **Bankline Shifting** with downstream-oriented signed-displacement conventions, improved intersection handling, and diagnostic quality-control flags including `SHARP_BEND`, `SHIFT_SPIKE`, and `IRREGULAR_PROGRESSION` (including old/new progression checks where applicable).
- Added inward/outward bank-adjustment interpretation to bankline-shifting outputs.
- Improved **Line sinuosity** fixed/sliding-window analysis and handling of incomplete windows.
- Improved **Local Curvature** input validation, numerical safeguards, and the angle-gradient/three-point method workflows.
- Added 16 automated regression checks and a GitHub Actions workflow. The Windows regression suite and Ubuntu CI passed following the QGIS field-type compatibility correction.

Version 2.1.0 was uploaded to the official QGIS Plugin Repository on 11 November 2026. Approval/public availability should be checked on the repository listing rather than inferred from upload alone.

## [2.0.0] - 2026-07-15

### Earlier six-tool public release

- Provided six river planform Processing tools: centerline generation, river width, bankline shifting, centerline shifting, sinuosity, and local curvature.
- Made RivaPlan available through the official QGIS Plugin Repository as an experimental plugin.

## Earlier development

Earlier experimental and reviewer-access versions preceded the QGIS repository releases. The earlier reviewer-access Zenodo archive is a separate version and should not be cited as the DOI for v2.1.0 or v2.1.1.
