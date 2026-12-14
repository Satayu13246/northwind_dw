import streamlit as st
import pandas as pd
import numpy as np
import duckdb
from pathlib import Path

st.markdown(
    '## Hello world: This is my first streamlit app: '
    '<span style="color: green;">Mr.Satayu Techo ID 683020594-7</span>',
    unsafe_allow_html=True,
)

db_path = Path(__file__).resolve().parent / "northwind_dw.duckdb"
con = duckdb.connect(str(db_path), read_only=True)

tables = con.execute("""
    select table_schema as actual_schema,
           case
               when table_schema = 'raw' then 'raw'
               when table_schema = 'staging' or ends_with(table_schema, '_staging') then 'staging'
               when table_schema = 'warehouse' or ends_with(table_schema, '_warehouse') then 'warehouse'
           end as schema,
           table_name as "table",
           table_type as type
    from information_schema.tables
    where table_schema in ('raw', 'staging', 'warehouse')
       or ends_with(table_schema, '_staging')
       or ends_with(table_schema, '_warehouse')
""").fetchdf()

row_counts = []
column_counts = []
for schema, table in zip(tables["actual_schema"], tables["table"]):
    count = con.execute(
        f'Select count(*) as n from "{schema}"."{table}"'
    ).fetchone()[0]
    row_counts.append(count)

    column_count = con.execute(
        """
        select count(*) 
        from information_schema.columns
        where table_schema = ? and table_name = ?
        """,
        [schema, table],
    ).fetchone()[0]
    column_counts.append(column_count)

tables["row_count"] = row_counts
tables["column_count"] = column_counts
con.close()

st.subheader("raw")
raw_tables = tables.loc[tables["schema"] == "raw"].drop(
    columns=["actual_schema", "schema"]
)
st.dataframe(raw_tables, hide_index=True)

for schema in ("staging", "warehouse"):
    st.subheader(schema)
    model_rows = []
    model_dir = Path(__file__).resolve().parent / "models" / schema
    for model_path in sorted(model_dir.rglob("*.sql")):
        model_name = model_path.stem
        matching_table = tables.loc[
            (tables["schema"] == schema) & (tables["table"] == model_name)
        ]
        if matching_table.empty:
            model_rows.append({
                "table": model_name,
                "type": "not materialized",
                "row_count": None,
                "column_count": None,
            })
        else:
            model = matching_table.iloc[0]
            model_rows.append({
                "table": model_name,
                "type": model["type"],
                "row_count": model["row_count"],
                "column_count": model["column_count"],
            })
    st.dataframe(
        pd.DataFrame(
            model_rows,
            columns=["table", "type", "row_count", "column_count"],
        ),
        hide_index=True,
    )