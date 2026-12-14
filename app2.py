import streamlit as st
import duckdb
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="คลังข้อมูล Northwind", layout="wide")
st.title('Hello world: This is my first streamlit app: :rainbow[Miss Bunyawee Pronniyomsiri] Id :violet[683020580-8]')

# เชื่อมต่อฐานข้อมูล DuckDB
DB_PATH = Path(__file__).resolve().parent / "northwind.duckdb"
if not DB_PATH.exists():
    DB_PATH = Path("northwind.duckdb")

con = duckdb.connect(str(DB_PATH), read_only=True)

st.title("คลังข้อมูล Northwind")
st.header("ตารางในคลังข้อมูล")

# ดึงรายชื่อตารางทั้งหมดจาก information_schema
tables_df = con.execute("""
    SELECT 
        table_schema AS schema,
        table_name AS "table",
        table_type AS type
    FROM information_schema.tables
    WHERE table_schema IN ('raw', 'main_staging', 'main_warehouse', 'staging', 'warehouse')
    ORDER BY 
        CASE 
            WHEN table_schema = 'raw' THEN 1
            WHEN table_schema IN ('staging', 'main_staging') THEN 2
            ELSE 3
        END,
        table_name
""").df()

# นับจำนวนแถว (rows) และจำนวนคอลัมน์ (columns) ของแต่ละตาราง
rows_list = []
cols_list = []
for _, r in tables_df.iterrows():
    sch, tbl = r["schema"], r["table"]
    row_cnt = con.execute(f'SELECT COUNT(*) FROM "{sch}"."{tbl}"').fetchone()[0]
    col_cnt = con.execute(f"""
        SELECT COUNT(*) FROM information_schema.columns 
        WHERE table_schema = '{sch}' AND table_name = '{tbl}'
    """).fetchone()[0]
    rows_list.append(row_cnt)
    cols_list.append(col_cnt)

tables_df["rows"] = rows_list
tables_df["columns"] = cols_list

# ปรับชื่อ schema ให้แสดงผลสวยเหมือนภาพตัวอย่าง (ตัดคำว่า main_ ออกตอนแสดงผล)
tables_df["schema_display"] = tables_df["schema"].replace({
    "main_staging": "staging",
    "main_warehouse": "warehouse"
})

# นับจำนวนตารางแยกตาม schema
raw_count = len(tables_df[tables_df["schema_display"] == "raw"])
stg_count = len(tables_df[tables_df["schema_display"] == "staging"])
wh_count = len(tables_df[tables_df["schema_display"] == "warehouse"])

# แสดงตัวเลข Metrics 3 คอลัมน์ด้านบน
col1, col2, col3 = st.columns(3)
col1.metric("schema raw", f"{raw_count} ตาราง")
col2.metric("schema staging", f"{stg_count} ตาราง")
col3.metric("schema warehouse", f"{wh_count} ตาราง")

# แสดงตารางข้อมูลทั้งหมดแบบเต็มความสูง (กางครบทุกแถว)
display_df = tables_df[["schema_display", "table", "type", "rows", "columns"]].rename(
    columns={"schema_display": "schema"}
)
st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True,
    height=(len(display_df) + 1) * 35 + 3
)

con.close()