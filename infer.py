import sys

def infer_schema(filepath):
    print(f"[*] Scanning {filepath} headers and data types...")
    # Simulated inference
    table_name = "raw_data"
    sql = f"CREATE TABLE {table_name} (\n"
    sql += "    id INTEGER PRIMARY KEY,\n"
    sql += "    timestamp TIMESTAMP,\n"
    sql += "    price FLOAT,\n"
    sql += "    metadata VARCHAR(255)\n"
    sql += ");"
    
    print("\n[SUCCESS] Inferred SQL Schema:\n")
    print(sql)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python infer.py <large_dataset.csv>")
        sys.exit(1)
    infer_schema(sys.argv[1])
