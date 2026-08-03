import duckdb
import json
import pandas as pd

class MonitoringMetrics:

    def __init__(
        self,
        database="paymentops_monitoring.duckdb"
    ):
        self.conn = duckdb.connect(database)

    def total_traces(self):

        return self.conn.sql("""
            SELECT COUNT(*)
            FROM paymentops_logs.records
        """).fetchone()[0]

    def token_usage(self):

        return self.conn.sql("""
            SELECT
                attributes__gen_ai_token_type,
                SUM(total) AS tokens
            FROM paymentops_logs.records__attributes__logfire_metrics__gen_ai_client_token_usage__details
            GROUP BY 1
            ORDER BY 1
        """).df()

    def models_used(self):

        return self.conn.sql("""
            SELECT DISTINCT
                attributes__gen_ai_request_model
            FROM paymentops_logs.records__attributes__logfire_metrics__gen_ai_client_token_usage__details
        """).df()

    def top_questions(self):

        return self.conn.sql("""
            SELECT
                created_at,
                attributes__question AS question
            FROM paymentops_logs.records
            WHERE attributes__question IS NOT NULL
            ORDER BY created_at DESC
            LIMIT 10
        """).df()
    def top_documents(self):

        return self.conn.sql("""
            SELECT
                value AS filename,
                COUNT(*) AS uses
            FROM paymentops_logs.records__attributes__documents
            GROUP BY value
            ORDER BY uses DESC
            LIMIT 10
        """).df()
    
    def latency_metrics(self):

        return self.conn.sql("""
            SELECT
                ROUND(AVG(attributes__latency_seconds),2) AS avg_latency,
                ROUND(MAX(attributes__latency_seconds),2) AS max_latency,
                ROUND(MIN(attributes__latency_seconds),2) AS min_latency
            FROM paymentops_logs.records
            WHERE attributes__latency_seconds IS NOT NULL
        """).df()
    def average_answer_length(self):

        return self.conn.sql("""
            SELECT
                ROUND(AVG(attributes__answer_length),0) AS avg_answer
            FROM paymentops_logs.records
            WHERE attributes__answer_length IS NOT NULL
        """).df()
    
    def most_used_documents(self):

        return self.conn.sql("""
            SELECT
                value AS document,
                COUNT(*) AS count
            FROM paymentops_logs.records__attributes__documents
            GROUP BY value
            ORDER BY count DESC
        """).df()

    def requests_over_time(self):

        return self.conn.sql("""
            SELECT
                DATE_TRUNC('hour', created_at) AS time,
                COUNT(*) AS requests
            FROM paymentops_logs.records
            GROUP BY 1
            ORDER BY 1
        """).df()
    def latency_over_time(self):

        return self.conn.sql("""
            SELECT
                DATE_TRUNC('hour', created_at) AS time,
                AVG(
                    epoch(end_timestamp - start_timestamp)
                ) AS latency_seconds
            FROM paymentops_logs.records
            WHERE 
                start_timestamp IS NOT NULL
                AND end_timestamp IS NOT NULL
            GROUP BY 1
            ORDER BY 1
        """).df()
    def token_over_time(self):

        return self.conn.sql("""
            SELECT
                DATE_TRUNC('hour', created_at) AS time,

                SUM(
                    attributes__gen_ai_aggregated_usage_input_tokens
                ) AS input_tokens,

                SUM(
                    attributes__gen_ai_aggregated_usage_output_tokens
                ) AS output_tokens

            FROM paymentops_logs.records

            GROUP BY 1
            ORDER BY 1
        """).df()
    def total_requests(self):

        result = self.conn.sql("""
            SELECT COUNT(*) AS total
            FROM paymentops_logs.records
        """).fetchone()

        return result[0]
    def total_cost(self):

        result = self.conn.sql("""
            SELECT
                SUM(
                attributes__logfire_metrics__operation_cost__total
                )

            FROM paymentops_logs.records
        """).fetchone()

        return result[0] or 0
    def rag_scores(self):

        with open(
            "data/evaluation/rag_results.json"
        ) as f:
            data = json.load(f)

        return pd.DataFrame(data)

    def rag_summary(self):

        import json
        import pandas as pd

        with open(
            "data/evaluation/rag_results.json"
        ) as f:

            df = pd.DataFrame(json.load(f))

        return df