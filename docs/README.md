# RivaPlan — Tool documentation

RivaPlan v2.2.0 is an experimental, open-source **QGIS Processing plugin** for river planform analysis. **Seven tools** are documented below, with input/output guidance, advanced controls and representative interface and result screenshots.

<p align="center"><img src="images/introduce_rivaplan.png" alt="RivaPlan provider with seven tools in QGIS Processing Toolbox" width="900"></p>

## Processing tools

| Tool | Purpose | User guide |
|---|---|---|
| Bank lines to centerline | Create a corridor centerline from paired banklines using Voronoi geometry and Dijkstra tracing; includes adjustable densification, bank-exclusion buffer and connectivity-aware terminal selection. | [Centerline generation](centerline.md) |
| Reverse Line Direction | Reverse a line's vertex order while preserving shape and attributes. | [Reverse Line Direction](reverse_line_direction.md) |
| River Width | Measure perpendicular bank-to-bank widths with automatic/manual transect search and `NO_WIDTH` diagnostic output. | [River Width](width.md) |
| Centerline shifting | Compare older/newer centerlines with signed displacement, raw and QC-processed outputs, and conditional reconstruction. | [Centerline shifting](centerline_shifting.md) |
| Bankline Shifting | Measure old-to-new bank movement with inward/outward classification, raw and QC-processed outputs, and conditional reconstruction. | [Bankline Shifting](bankline_shifting.md) |
| Line sinuosity | Compute fixed or sliding-window sinuosity with completeness status. | [Sinuosity](sinuosity.md) |
| Local Curvature | Calculate angle-gradient and/or three-point circumcircle curvature. | [Local Curvature](curvature.md) |

## Quick-start example

1. Open QGIS and install or enable **RivaPlan**. As an experimental plugin, it may require enabling **Show also experimental plugins** in the Plugin Manager.
2. Load a matching pair of left/right river-bankline vector layers from [`sample_data/`](../sample_data/) (historical, extended natural, multiple-operator and synthetic datasets). Confirm their CRS and geometry validity.
3. Open **Bank lines to centerline** and select one continuous left-bank and one continuous right-bank feature. Use a projected CRS with metre units. Start with **5 m densification** and **0.50 m bank-exclusion buffer** and automatic terminal snapping (**0 m**).
4. Run the algorithm, inspect the generated centerline and check its Processing Log for warnings.
5. Check upstream/downstream orientation; use **Reverse Line Direction** if the vertex order is reversed.
6. Run **River Width** on the centerline and same-date banks. Check `QC_Status`, especially `NO_WIDTH`.
7. For multi-date analyses, supply old/new centerlines or banks to the migration tools; compare raw and QC-processed outputs by chainage, review `QC_Status`, `QC_Flags` and `Method`, and use a consistent downstream direction.
8. Run sinuosity and curvature on a continuous centerline, using comparable window/sampling settings across dates.

> See the [sample-data README](../sample_data/README.md) for the updated folder structure and naming conventions. Interface images are representative; the v2.2.0 parameter descriptions document the new settings and outputs.

## System requirements and limitations

- **Declared QGIS minimum:** 3.28, per plugin metadata. This is a declared requirement, **not evidence that every algorithm has been tested against QGIS 3.28**.
- **Verified test environment:** RivaPlan v2.2.0 passed all 23 defined regression checks in Windows QGIS 3.40.13-Bratislava on 9 December 2026 (no failures or skips). All 22 portable regression checks passed on Ubuntu 24.04 using QGIS 3.34.4-Prizren and Python 3.12.3 (GitHub Actions, commit `cf6983f`). The two suites have different scopes; neither establishes exhaustive coverage or universal compatibility.
- **CRS:** metric analyses require a projected working CRS with metre units.
- **Centerline model:** two distinct, continuous banklines bounding one corridor; does not individually resolve multiple branches in entire river networks.
- **Capacity:** no universal maximum vertex count or complete network-size benchmark has been established. Runtime depends on reach complexity and vertex density.
- **Quality control:** inspect unresolved REVIEW records and missing raw measurements; interpret WARNING in context. A PASS classification does not establish independent accuracy.

## Further information

- [Main repository and installation instructions](../README.md)
- [Sample datasets](../sample_data/)
- [Regression tests](../tests/)
- [Project source code](https://github.com/Rohit-Sharma-21/RivaPlan)
