# Centerline Shifting

The **Centerline shifting** tool quantifies geometric displacement between river centerlines representing two different time periods.

The newer centerline is used as the reference for generating regularly spaced chainage points and perpendicular transects.

---

## Tool Location

In QGIS, open:

**Processing Toolbox → RivaPlan → Centerline shifting**

---

## Input Parameters

| Parameter | Description |
|---|---|
| **Chainage Interval** | Distance between consecutive measurement locations. The default value is 100 m. |
| **New Centerline** | Centerline representing the more recent time period. |
| **Old Centerline** | Centerline representing the earlier time period. |
| **Working CRS (advanced)** | Optional projected CRS in metres; defaults to newer centerline CRS. |
| **Transect search method** | Automatic full extent diagonal on each side, or manual. |
| **Manual search distance on EACH side (m)** | Optional search limit; default 500 m if manual mode is selected. |
| **Centerline Shifting (Hub Lines)** | Raw perpendicular displacement line layer. |
| **Centerline Shifting (QC Processed)** | Final measurable displacement lines after QC and conditional reconstruction. |

---

## Tool Interface

<p align="center">
  <img src="images/centerline_shifting_tool.png" alt="RivaPlan Centerline Shifting tool" width="900">
</p>

---

> Interface illustration: v2.2.0 additionally provides a QC-processed output and the advanced QC settings described in this guide.

## Method

Centerline shifting is calculated through the following workflow:

1. The new and old centerlines are reprojected to the selected working CRS.

2. Chainage points are generated at the specified interval along the **new centerline**.

3. Perpendicular transects are generated at each chainage location.

4. The transects are intersected with the old centerline.

5. Candidate connections are constructed between the new-centerline chainage points and the corresponding old-centerline intersections.

6. Where multiple intersections occur for one chainage, the shortest connection to the principal chainage point is retained.

7. The length of the retained connection is calculated as the centerline-shifting magnitude.

8. The local orientation of the new centerline and the direction of the shifting line are compared to classify movement as Left or Right.

9. A signed shifting value is generated, followed by QC and conditional reconstruction as described below.

---

## Output

Two line layers are returned: the original perpendicular measurements and the QC-processed measurements, connecting corresponding positions on the new and old centerlines.

<p align="center">
  <img src="images/centerline_shifting_output.png" alt="Centerline shifting output generated using RivaPlan" width="900">
</p>

The illustration is a representative displacement output. Both v2.2.0 layers share the following attribute schema:

| Attribute | Description |
|---|---|
| **Chainage** | Distance along the new centerline. |
| **Shift** | Absolute displacement (m); straight-line length for proportional reconstruction. |
| **Direction** | Direction of movement: Left, Right, or No Shift. |
| **SignedShift** | Signed newer-vs-older displacement relative to downstream-oriented reference: **negative downstream-left; positive downstream-right**. |
| **QC_Status** | Raw or final QC classification (see below). |
| **QC_Flags** | Semicolon-separated diagnostic flags for the relevant processing stage. |
| **Method** | `ORIGINAL`, `WINDOW` or `PROPORTIONAL`; all raw records use `ORIGINAL`. |

---

## Reference Centerline

The **new centerline** acts as the reference geometry.

Therefore:

- chainage locations are generated along the new centerline,
- perpendicular transects are oriented according to the new centerline, and
- shifting distances are measured from the new centerline toward the old centerline.

This convention should be used consistently when comparing different time periods.

---

## Chainage Interval

The selected chainage interval determines how frequently centerline migration is sampled.

Smaller intervals provide greater spatial detail, whereas larger intervals provide a more generalized representation of river migration.

---

## Input Data Recommendations

For reliable results:

- The old and new centerlines should represent approximately the same river reach.
- Centerlines should follow a consistent upstream-to-downstream orientation where possible.
- Correct major geometry errors before analysis.
- Use a projected working CRS with metre units.
- Select a chainage interval suitable for the river size and degree of curvature.

---

## Notes

If several intersections occur at one chainage, the algorithm retains the intersection producing the shortest connection to the corresponding new-centerline chainage point.

Intermediate diagnostics remain internal; the two displacement layers and processing summary are returned.

## Advanced parameters and QC interpretation

| Setting | Default | Meaning |
|---|---:|---|
| Sharp-bend threshold | 10° | Flags abrupt reference-centerline direction changes (`SHARP_BEND`). |
| Shift-spike multiplier | 2.0 | Compares displacement against the median of up to five neighbouring chainages on either side, excluding the current location (`SHIFT_SPIKE`). |
| Centerline progression lower factor | 0.5 | Lower expected longitudinal progression relative to the reference chainage step. |
| Centerline progression upper factor | 1.5 | Upper expected longitudinal progression relative to the reference chainage step. |

These thresholds are practical defaults, not universally optimal settings. Initial screening also detects intersecting displacement lines (`TRANSECT_CROSSING`), including non-adjacent chainages. Progression is evaluated along the old centerline (`IRREGULAR_PROGRESSION`).

## Quality control and reconstruction

1. **Original perpendicular measurements:** retain the initial intersections and displacements with diagnostic QC flags. The raw layer is not modified by reconstruction.
2. **Local perpendicular reconstruction (`WINDOW`):** use a chord spanning half the reference chainage interval on either side of the sampling location (limited to the reference line extent) to estimate local orientation. Recalculate perpendicular intersections for eligible records. Candidates with hard geometric conflicts are rejected or reverted to their original measurements.
3. **Proportional reconstruction (`PROPORTIONAL`):** after reassessing the active measurements, identify consecutive blocks still requiring geometric review. Where reliable upstream and downstream anchors exist, reconstruct the block using proportional longitudinal correspondence between fixed anchors. The old centerline position is interpolated along its arc length while the new centerline chainage remains fixed. Unbounded blocks or blocks without suitable anchors cannot be reconstructed by this step.
4. **Final QC:** reassess the resulting displacements, including longitudinal progression, transect intersections and endpoint consistency. Retain unresolved cases for review.

Proportional reconstruction produces straight correspondence vectors that are not necessarily perpendicular to the reference centerline. Geometric consistency does not establish independent displacement accuracy or actual migration trajectories.

| Output | QC_Status | Interpretation |
|---|---|---|
| Raw | `PASS` | No initial review trigger detected. |
| Raw | `REVIEW` | Candidate for inspection or reconstruction. |
| Raw | `NO_INTERSECTION` | Missing or unusable intersections; displacement is NULL. |
| Processed | `PASS` | No final detected issue. |
| Processed | `WARNING` | Contextual warning without a detected hard geometric conflict. |
| Processed | `REVIEW` | Unresolved geometric concern; prioritize spatial inspection. |

Compare the raw and processed layers using `Chainage`. The processed layer retains measurable records, while missing or invalid pairs remain in the raw layer for inspection. Contextual warnings (for example sharp bends, shift spikes, unusual progression or oblique displacement) are not automatic evidence of error. Inspect remaining `REVIEW` records, missing measurements and warnings in their geomorphological context. GeoPackage is recommended to preserve attribute names and flag text.

For oblique reconstructed vectors, `SignedShift` uses the direction sign and full displacement magnitude rather than the perpendicular component.

[Return to tool documentation](README.md)
