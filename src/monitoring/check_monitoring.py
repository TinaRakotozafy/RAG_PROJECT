import duckdb


conn = duckdb.connect(
    "paymentops_monitoring.duckdb"
)


print("Tables:")

print(
    conn.sql("""
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema='paymentops_logs';
    """)
)


print("\nSample traces:")

print(
    conn.sql("""
        SELECT *
        FROM paymentops_logs.records
        LIMIT 5;
    """)
)