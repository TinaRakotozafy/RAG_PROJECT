from src.dashboard.metrics import MonitoringMetrics


metrics = MonitoringMetrics()


print("\nRequests")
print(metrics.requests_over_time())


print("\nLatency")
print(metrics.latency_over_time())


print("\nTokens")
print(metrics.token_over_time())