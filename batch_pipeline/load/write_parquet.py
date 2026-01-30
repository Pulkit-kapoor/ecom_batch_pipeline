from pathlib import Path

def write_parquet(df, output_path, partition_col):
    output_path = Path(output_path)
    output_path.mkdir(parents=True, exist_ok=True)

    for date, partition_df in df.groupby(partition_col):
        partition_dir = output_path / f"{partition_col}={date}"
        partition_dir.mkdir(exist_ok=True)
        partition_df.to_parquet(partition_dir / "data.parquet", index=False)
