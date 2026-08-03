import duckdb


conn = duckdb.connect(
    "paymentops_monitoring.duckdb"
)


print("\n=== Number of traces ===")

print(
    conn.sql("""
    SELECT COUNT(*)
    FROM paymentops_logs.records
    """)
)


print("\n=== Models used ===")

print(
    conn.sql("""
    SELECT DISTINCT
        attributes__gen_ai_request_model
    FROM paymentops_logs.records__attributes__logfire_metrics__gen_ai_client_token_usage__details
    """)
)


print("\n=== Token usage ===")

print(
    conn.sql("""
    SELECT
        attributes__gen_ai_request_model,
        attributes__gen_ai_token_type,
        SUM(total) AS tokens
    FROM paymentops_logs.records__attributes__logfire_metrics__gen_ai_client_token_usage__details
    GROUP BY 1,2
    """)
)