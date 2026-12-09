# Bankline Shifting

The **Bankline Shifting** tool quantifies geometric displacement between river banklines from two different time periods.

The analysis uses regularly spaced chainage points along a reference centerline and perpendicular transects to identify corresponding positions on the old and new banklines.

---

## Tool Location

In QGIS, open:

**Processing Toolbox → RivaPlan → Bankline Shifting**

---

## Input Parameters

| Parameter | Description |
|---|---|
| **Chainage Interval** | Distance between consecutive measurement locations along the centerline. The default value is 100 m. |
| **Centerline** | Reference river centerline used for generating chainage points and perpendicular transects. |
| **New Bank Line** | Bankline representing the more recent time period. |
| **Old Bank Line** | Bankline representing the earlier time period. |
| **Working CRS (advanced)** | Optional projected CRS in metres; defaults to the reference centerline CRS. |
| **Select the Bank** | Specifies whether the analysis represents the Left Bank or Right Bank. |
| **Transect search method** | Automatic full input-extent diagonal on each side, or manual search. |
| **Manual search distance on EACH side (m)** | Search limit (default 500 m) when manual mode is selected. |
| **Bankline Shifting (Displacement Lines)** | Raw perpendicular displacement line layer. |
| **Bankline Shifting (QC Processed)** | Final measurable displacement lines after QC and conditional reconstruction. |

A projected working CRS in **metres is required**.

---

## Tool Interface

<p align="center">
  <img src="images/bankline_shifting_tool.png" alt="RivaPlan Bankline Shifting tool" width="900">
</p>

---

> Interface illustration: v2.2.0 additionally provides a QC-processed output and the advanced QC settings described in this guide.

## Method

Bankline shifting is calculated through the following workflow:

1. The centerline, old bankline, and new bankline are reprojected to the selected working CRS.

2. Chainage points are generated along the centerline at the user-defined interval.

3. Perpendicular transects are generated at the chainage locations.

4. Each transect is intersected with the new bankline.

5. If multiple intersections occur for a chainage, the intersection closest to the corresponding centerline point is retained.

6. The same procedure is applied to the old bankline.

7. Distances are calculated between:
   - the centerline and old bankline,
   - the centerline and new bankline, and
   - the old and new bankline positions.

8. The distance between the old and new bankline positions represents the magnitude of bankline shifting.

9. The downstream reference orientation determines left/right movement; the selected bank side determines inward/outward adjustment.

10. Signed displacement and bank adjustment are calculated, followed by QC and conditional reconstruction as described below.

---

## Output

Two line layers are returned: the original perpendicular measurements and the QC-processed measurements, both associated with fixed reference-centerline chainages.

<p align="center">
  <img src="images/bankline_shifting_outputs.png" alt="Bankline shifting output generated using RivaPlan" width="900">
</p>

The illustration is a representative displacement output. Both v2.2.0 layers share the following attribute schema:

| Attribute | Description |
|---|---|
| **Chainage** | Distance along the reference centerline. |
| **Shift** | Absolute displacement (m); straight-line length for proportional reconstruction. |
| **Direction** | Direction of movement: Left, Right, No Shift, or Along (nonzero displacement with negligible lateral component). |
| **SignedShift** | Old-to-new displacement: negative downstream-left, positive downstream-right, assuming downstream-oriented reference centerline. |
| **BankChange** | Signed bank adjustment: negative outward from channel interior, positive inward. |
| **BankStatus** | `OUTWARD`, `INWARD`, `NO_CHANGE` or `ALONG` geometric adjustment. |
| **QC_Status** | Raw or final QC classification (see below). |
| **QC_Flags** | Semicolon-separated diagnostic flags for the relevant processing stage. |
| **Method** | `ORIGINAL`, `WINDOW` or `PROPORTIONAL`; all raw records use `ORIGINAL`. |

---

## Selecting Left or Right Bank

**Select the bank** distinguishes inward from outward adjustments on the chosen bank. SignedShift is always downstream-left negative/downstream-right positive, while BankChange uses the channel interior as its reference.

Available options are:

- **Left Bank**
- **Right Bank**

The old and new banklines supplied to the tool should therefore represent the same side of the river. For the left bank, `BankChange` equals `SignedShift`; for the right bank, it is the negative of `SignedShift`. Along displacements have zero signed lateral direction. Inward/outward movement does not independently establish erosion or deposition.

---

## Chainage Interval

The chainage interval controls the spatial spacing of migration measurements.

For example:

- `50 m` produces measurements approximately every 50 m.
- `100 m` produces measurements approximately every 100 m.

Smaller intervals provide greater spatial detail but generate more measurement points.

---

## Input Data Recommendations

For reliable bankline-shifting analysis:

- The old and new banklines should represent the same river bank.
- Use a centerline corresponding to the analysed river reach.
- Ensure that the datasets cover approximately the same longitudinal extent.
- Correct major geometry or topology errors before processing.
- Use a projected working CRS with metre units.
- Use a chainage interval appropriate for the scale and sinuosity of the river.

---

## Notes

Where multiple bankline intersections occur along a transect, RivaPlan retains the intersection nearest to the corresponding centerline chainage point.

Equally near distinct crossings may produce `INVALID_PAIR` with NULL displacement. Intermediate diagnostics remain internal; the two displacement layers and processing summary are returned.

## Advanced parameters and QC interpretation

| Setting | Default | Meaning |
|---|---:|---|
| Sharp-bend threshold | 10° | Flags abrupt reference-centerline direction changes (`SHARP_BEND`). |
| Shift-spike multiplier | 2.0 | Compares displacement against the median of up to five neighbouring chainages on either side, excluding the current location (`SHIFT_SPIKE`). |
| Bankline progression lower factor | 0.5 | Lower expected longitudinal progression relative to the reference chainage step. |
| Bankline progression upper factor | 1.5 | Upper expected longitudinal progression relative to the reference chainage step. |

These thresholds are practical defaults, not universally optimal settings. Initial screening also detects intersecting displacement lines (`TRANSECT_CROSSING`), including non-adjacent chainages. Progression is evaluated along both old and new banklines (`IRREGULAR_PROGRESSION_OLD`, `IRREGULAR_PROGRESSION_NEW`). If a continuous route cannot be assembled, progression diagnostics may be unavailable (`IRREGULAR_PROGRESSION_UNAVAILABLE` or final `PROGRESSION_UNAVAILABLE_OLD/NEW`).

## Quality control and reconstruction

1. **Original perpendicular measurements:** retain the initial intersections and displacements with diagnostic QC flags. The raw layer is not modified by reconstruction.
2. **Local perpendicular reconstruction (`WINDOW`):** use a chord spanning half the reference chainage interval on either side of the sampling location (limited to the reference line extent) to estimate local orientation. Recalculate perpendicular intersections for eligible records. Candidates with hard geometric conflicts are rejected or reverted to their original measurements.
3. **Proportional reconstruction (`PROPORTIONAL`):** after reassessing the active measurements, identify consecutive blocks still requiring geometric review. Where reliable upstream and downstream anchors exist, reconstruct the block using proportional longitudinal correspondence between fixed anchors. Old and new bankline positions are interpolated independently along their respective arc lengths. Unbounded blocks or blocks without suitable anchors cannot be reconstructed by this step.
4. **Final QC:** reassess the resulting displacements, including longitudinal progression, transect intersections and endpoint consistency. Retain unresolved cases for review.

Proportional reconstruction produces straight correspondence vectors that are not necessarily perpendicular to the reference centerline. Geometric consistency does not establish independent displacement accuracy or actual migration trajectories.

| Output | QC_Status | Interpretation |
|---|---|---|
| Raw | `PASS` | No initial review trigger detected. |
| Raw | `REVIEW` | Candidate for inspection or reconstruction. |
| Raw | `NO_INTERSECTION` / `INVALID_PAIR` | Missing or unusable intersections; displacement is NULL. |
| Processed | `PASS` | No final detected issue. |
| Processed | `WARNING` | Contextual warning without a detected hard geometric conflict. |
| Processed | `REVIEW` | Unresolved geometric concern; prioritize spatial inspection. |

Compare the raw and processed layers using `Chainage`. The processed layer retains measurable records, while missing or invalid pairs remain in the raw layer for inspection. Contextual warnings (for example sharp bends, shift spikes, unusual progression or oblique displacement) are not automatic evidence of error. Inspect remaining `REVIEW` records, missing measurements and warnings in their geomorphological context. GeoPackage is recommended to preserve attribute names and flag text.

For oblique reconstructed vectors, `SignedShift` uses the direction sign and full displacement magnitude rather than the perpendicular component.

[Return to tool documentation](README.md)
