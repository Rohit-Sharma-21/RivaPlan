# RivaPlan v2.2.0 migration QC regression tests

`run_remaining_qc_tests.py` preserves four synthetic checks of raw migration measurements: centerline `SHIFT_SPIKE` and `IRREGULAR_PROGRESSION`, and bankline `SHIFT_SPIKE` and `IRREGULAR_PROGRESSION_OLD`. It explicitly creates both raw and processed outputs, but these four checks assess the raw diagnostic flags and `REVIEW` status only.

The six additional checks in `run_v220_tests.py` assess the updated terminal-selection settings, intersecting-bank rejection, raw/processed output consistency, window reconstruction and missing intersections. Final contextual `WARNING` is distinct from unresolved `REVIEW`.

Run either batch in the QGIS Python Console with v2.2.0 enabled, or run all batches via `run_standalone.py`. See [test overview](README.md). Runtime verification of this revised portable suite is required before claiming it passes.
