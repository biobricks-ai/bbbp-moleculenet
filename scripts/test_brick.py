import os
import json
import pyarrow.parquet as pq
import sys

def check_file_exists(path):
    if not os.path.exists(path):
        print(f"ERROR: {path} does not exist.")
        return False
    return True

def validate_json(path):
    try:
        with open(path, 'r') as f:
            json.load(f)
        return True
    except json.JSONDecodeError as e:
        print(f"ERROR: {path} is not valid JSON: {e}")
        return False

def validate_parquet(path):
    try:
        table = pq.read_table(path)
        print(f"Parquet file has {table.num_rows} rows and {table.num_columns} columns.")
        return True, table.num_rows
    except Exception as e:
        print(f"ERROR: {path} is not valid Parquet: {e}")
        return False, 0

def main():
    print("Running brick validation...")
    
    files_to_check = [
        ".bb/brick.jsonld",
        ".bb/provenance.jsonld",
        ".bb/datapackage.json",
        "brick/data.parquet"
    ]
    
    all_passed = True
    
    for f in files_to_check:
        if not check_file_exists(f):
            all_passed = False
    
    if not all_passed:
        sys.exit(1)
        
    for f in files_to_check[:3]:
        if not validate_json(f):
            all_passed = False
            
    valid_parquet, rows = validate_parquet("brick/data.parquet")
    if not valid_parquet:
        all_passed = False
        
    # Check if parquet columns match datapackage
    try:
        with open(".bb/datapackage.json", 'r') as f:
            dp = json.load(f)
            schema_cols = [c['name'] for c in dp['tables'][0]['tableSchema']['columns']]
            
        table = pq.read_table("brick/data.parquet")
        parquet_cols = table.column_names
        
        # Check if all schema cols are in parquet
        for col in schema_cols:
            if col not in parquet_cols:
                print(f"ERROR: Column {col} defined in datapackage but not found in parquet.")
                all_passed = False
                
        # Check if all parquet cols are in schema (optional but good practice)
        for col in parquet_cols:
            if col not in schema_cols:
                print(f"WARNING: Column {col} in parquet but not defined in datapackage.")
                
    except Exception as e:
        print(f"ERROR checking schema match: {e}")
        all_passed = False

    if all_passed:
        print(f"Validation passed! Rows: {rows}")
        sys.exit(0)
    else:
        print("Validation failed.")
        sys.exit(1)

if __name__ == "__main__":
    main()
