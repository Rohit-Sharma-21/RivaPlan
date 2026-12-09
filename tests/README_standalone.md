# Standalone RivaPlan regression runner

`run_standalone.py` runs the five synthetic test batches in a standalone QGIS Python process. It registers the local repository provider and seven algorithm modules, without changing any plugin installed in a QGIS profile.

## Windows

Open the OSGeo4W Shell provided with QGIS, change directory to the repository root (containing `provider.py`), and run:

```bat
python-qgis.bat tests\run_standalone.py
```

Depending on the installation, use `python-qgis-ltr.bat` instead, or the full path to the corresponding launcher. An explicit QGIS prefix can be supplied with `--prefix`; `--plugin-dir` can identify a different repository root.

## Linux / CI

With QGIS Python bindings and Processing installed, run from the repository root:

```sh
QT_QPA_PLATFORM=offscreen /usr/bin/python3 tests/run_standalone.py
```

## Results

The updated suite expects `STANDALONE RESULT: 22/22 tests passed`. Exit code 0 indicates that all 22 checks passed; exit code 1 indicates a regression failure; exit code 2 indicates a bootstrap or suite-count error. Temporary outputs are retained for inspection. Do not run with Python optimization (`-O`), which disables assertions.

This is a new portable suite, distinct from the 23-check installed-plugin Windows verification completed on 9 December 2026. Run it before reporting new CI results. See [test overview](README.md) for the scope and limitations.
