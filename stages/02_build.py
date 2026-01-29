import pandas as pd
import os
import pyarrow as pa
import pyarrow.parquet as pq

def main():
    input_path = "download/BBBP.csv"
    output_path = "brick/data.parquet"
    
    print(f"Reading {input_path}...")
    df = pd.read_csv(input_path)
    
    # Basic cleaning if necessary
    # Check for smiles column
    print("Columns:", df.columns)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    print(f"Writing to {output_path}...")
    table = pa.Table.from_pandas(df)
    pq.write_table(table, output_path)
    print("Build complete.")

if __name__ == "__main__":
    main()
