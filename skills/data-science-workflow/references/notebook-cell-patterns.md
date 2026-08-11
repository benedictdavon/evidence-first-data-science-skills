# Notebook cell patterns

Use these as compact patterns, not fixed variable names or a mandatory inspection order.

## Input identity and working copy

```python
from pathlib import Path
import hashlib

source_path = Path("data/input.csv")
source_sha256 = hashlib.sha256(source_path.read_bytes()).hexdigest()
provenance = {
    "source": str(source_path),
    "sha256": source_sha256,
    "scope": "document rows/time range here",
}
df_raw = pd.read_csv(source_path)
df_work = df_raw.copy(deep=True)
```

For very large, remote, query-backed, or streaming inputs, record a stable snapshot/query/version instead of hashing or loading everything into memory.

## Structure, schema, and units

```python
print("shape:", df_raw.shape)
display(df_raw.head())
display(df_raw.sample(min(5, len(df_raw)), random_state=42))
schema = pd.DataFrame({
    "dtype": df_raw.dtypes.astype(str),
    "non_null_n": df_raw.notna().sum(),
    "nunique": df_raw.nunique(dropna=False),
})
display(schema)
expected_units = {
    "temperature": "degC",
    "duration": "s",
}
```

Keep units in schema metadata, column names, or a nearby data dictionary. Do not infer units from values alone.

## Missingness, cardinality, and duplicates

```python
quality = pd.DataFrame({
    "missing_n": df_raw.isna().sum(),
    "missing_pct": df_raw.isna().mean().mul(100),
    "nunique": df_raw.nunique(dropna=False),
    "dtype": df_raw.dtypes.astype(str),
}).sort_values(["missing_pct", "nunique"], ascending=[False, False])
display(quality)
print("duplicate rows:", int(df_raw.duplicated().sum()))
print("duplicate keys:", int(df_raw.duplicated(key_cols).sum()))
```

Repeat missingness and duplicate checks by relevant site, session, device, label, or period when pooled counts can hide collection differences.

## Ranges and sentinel values

```python
numeric = df_work.select_dtypes(include="number")
display(numeric.describe(percentiles=[0.01, 0.25, 0.5, 0.75, 0.99]).T)
sentinels = {-999, -1}
sentinel_counts = df_work.isin(sentinels).sum().sort_values(ascending=False)
display(sentinel_counts[sentinel_counts.gt(0)].rename("sentinel_n").to_frame())
```

Define impossible ranges from measurement knowledge. Treat skewness, normality tests, and generic outlier cutoffs as question-dependent diagnostics, not mandatory first steps.

## Independent-unit support

```python
support = (
    df_work.groupby(["site_id", "subject_id"], dropna=False)
    .agg(rows=("target", "size"), events=("target", "sum"))
    .reset_index()
)
display(support)
```

Report both lower-level rows and the independent units used for evaluation or inference.

## Explicit write gate

```python
WRITE_OUTPUTS = False
if WRITE_OUTPUTS:
    output_dir.mkdir(parents=True, exist_ok=True)
    # write explicitly
```

Do not hide filesystem or database writes inside helpers when the notebook should be read-only by default.

See the [research foundations](../../../RESEARCH_FOUNDATIONS.md#provenance-data-quality-and-reproducibility) for the evidence basis.
