# Notebook cell patterns

Use as patterns, not fixed variable names.

## Structure

```python
print("shape:", df_raw.shape)
display(df_raw.head())
display(df_raw.sample(min(5, len(df_raw)), random_state=42))
display(df_raw.dtypes.rename("dtype").to_frame())
df_raw.info(memory_usage="deep")
```

## Missingness, cardinality, duplicates

```python
missing = pd.DataFrame({
    "missing_n": df_raw.isna().sum(),
    "missing_pct": df_raw.isna().mean().mul(100),
    "nunique": df_raw.nunique(dropna=False),
    "dtype": df_raw.dtypes.astype(str),
}).sort_values(["missing_pct", "nunique"], ascending=[False, False])

display(missing)
print("duplicate rows:", df_raw.duplicated().sum())
```

## Numeric summaries

```python
num_cols = df_work.select_dtypes(include="number").columns.tolist()
display(df_work[num_cols].describe().T)

display(
    df_work[num_cols]
    .skew(numeric_only=True)
    .rename("skew")
    .sort_values(ascending=False)
    .to_frame()
)
```

## Key/group frequencies

```python
for col in key_cols:
    print(f"\n{col}")
    display(
        df_work[col]
        .value_counts(dropna=False, normalize=True)
        .head(20)
        .rename("share")
        .to_frame()
    )
```

## Explicit write gate

```python
WRITE_OUTPUTS = False

if WRITE_OUTPUTS:
    output_dir.mkdir(parents=True, exist_ok=True)
    # write explicitly
```

Do not hide filesystem/database writes inside helpers when the notebook should be read-only by default.
