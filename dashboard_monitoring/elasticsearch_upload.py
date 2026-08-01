from elasticsearch import Elasticsearch
import pandas as pd

# Connect to Elasticsearch = Elasticsearch([{'host': 'localhost', 'port': 9200}])(running locally on port 9200)
es = Elasticsearch(
    "http://localhost:9200",
    verify_certs=False,
    ssl_show_warn=False,
    skip_product_check=True
)


# Load the ML feature data
df = pd.read_csv("datasets/bulk_dns_results.csv")

# Index name in Elasticsearch
index_name = "dns_cloaking_results"

# Create index (optional: define mappings later)
if not es.indices.exists(index=index_name):
    es.indices.create(index=index_name)

# Upload rows
for _, row in df.iterrows():
    doc = {
        "domain": row['Domain'],
        "dns_server": row['DNS_Server'],
        "dns_ip": row['DNS_IP'],
        "response_ip": row['Response_IP'],
        "suspicious": row['Suspicious']
    }
    es.index(index=index_name, body=doc)

print("✅ Uploaded DNS scan results into Elasticsearch")