# RivaPlan v2.2.0 regression tests

The portable suite uses synthetic vector geometries in a projected metric CRS and tests the seven Processing algorithms. It writes temporary GeoPackages, does not edit plugin source files or input data, and requires QGIS Python bindings and Processing (no pytest dependency).

## Test batches

| Script | Checks | Scope |
|---|---:|---|
| `run_smoke_tests.py` | 5 | Registration and new parameters, line reversal, width, centerline displacement and bank adjustment signs |
| `run_additional_tests.py` | 4 | Fixed/sliding sinuosity, straight-line curvature, geographic CRS rejection |
| `run_generation_qc_tests.py` | 3 | Straight-corridor extraction, sharp-bend QC, invalid progression thresholds |
| `run_remaining_qc_tests.py` | 4 | Raw shift-spike and progression flags |
| `run_v220_tests.py` | 6 | Connectivity-aware terminal selection on a straight corridor, intersecting-bank rejection, raw/processed outputs, window reconstruction and contextual warnings, missing intersection handling |
| **Total** | **22** | **16 retained checks and 6 new checks** |

Run all batches with `run_standalone.py` using the QGIS Python environment; see [standalone instructions](README_standalone.md). Individual batches can also be run inside the QGIS Python Console with the installed v2.2.0 provider enabled.

## Verification scope

On 9 December 2026, the installed v2.2.0 plugin passed a separate 23-check Windows regression suite in QGIS 3.40.13-Bratislava (13 synthetic checks, four natural centerline configurations and six manuscript migration-count comparisons). The natural centerline cases included three configurations that required connectivity-aware terminal adjustment. All six migration datasets reproduced the baseline counts, including proportional reconstruction counts. This historical verification does not establish feature-by-feature equivalence.

The portable 22-check suite here is a revised suite, not that same 23-check suite. Its runtime results must be obtained separately. The portable terminal-selection check exercises the explicit snapping limit and routing on a simple corridor; it does not recreate a disconnected-nearest-terminal case. The portable suite checks window reconstruction and QC output handling, but does not require a proportional reconstruction on a synthetic case. The manuscript-specific checks used local experimental inputs and are not included as automated CI requirements.

Passing these checks does not establish exhaustive code coverage, independent positional accuracy, a universal dataset-size limit, or compatibility with all QGIS releases. Keep Python assertions enabled (do not use `python -O`).
