import sys
import duckdb
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "northwind.duckdb"

def main():
    if len(sys.argv) < 2:
        print('Usage: python scripts/query.py "<SQL_QUERY_OR_FILE_PATH>"')
        return

    arg = sys.argv[1]
    path = Path(arg)
    if path.suffix.lower() == ".sql":
        if not path.is_file():
            raise FileNotFoundError(f"SQL file not found: {path}")
        sql = path.read_text(encoding="utf-8")
    else:
        sql = arg

    con = duckdb.connect(str(DB_PATH))
    result = con.execute(sql).fetchall()
    cols = [desc[0] for desc in con.description]

    print(" | ".join(cols))
    print("-" * 60)
    for row in result:
        print(" | ".join(str(val) for val in row))
    con.close()

if __name__ == "__main__":
    main()