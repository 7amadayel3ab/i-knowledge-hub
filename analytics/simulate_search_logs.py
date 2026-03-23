"""
Simulates a month of search queries with null results, repeats, etc.
Outputs search_logs.csv for analysis.
"""
import random
import csv
from datetime import datetime, timedelta

# Sample queries
all_queries = [
    "password reset", "how to refund", "vpn not working", "change password",
    "forgot password", "refund policy", "vpn error 403", "new crm", "salesforce",
    "billing dispute", "refund process", "cannot connect vpn", "password",
    "vpn", "refund", "crm onboarding", "tax invoice"
]

# Some queries that would have null results
null_queries = [
    "how to change email", "reset pin", "credit card expiry", "service status"
]

def generate_logs(days=30):
    logs = []
    start_date = datetime.now() - timedelta(days=days)
    
    for i in range(days):
        date = start_date + timedelta(days=i)
        num_queries = random.randint(50, 200)
        for _ in range(num_queries):
            # 15% chance of null query
            if random.random() < 0.15:
                query = random.choice(null_queries)
                null = True
            else:
                query = random.choice(all_queries)
                null = False
            
            # Repeat rate: 20% of queries are repeated from same day
            repeat = random.random() < 0.2
            
            logs.append({
                "timestamp": date.strftime("%Y-%m-%d %H:%M:%S"),
                "query": query,
                "null_result": null,
                "repeat": repeat
            })
    
    with open("search_logs.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp", "query", "null_result", "repeat"])
        writer.writeheader()
        writer.writerows(logs)
    
    print(f"Generated {len(logs)} log entries in search_logs.csv")

if __name__ == "__main__":
    generate_logs()