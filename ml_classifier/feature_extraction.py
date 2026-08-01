# ml_classifier/feature_extraction.py
import pandas as pd

def extract_features(input_csv):
    df = pd.read_csv(input_csv)

    features = []
    labels = []

    grouped = df.groupby('Domain')

    for domain, group in grouped:
        ips = group['Response_IP'].tolist()
        dns_servers = group['DNS_Server'].tolist()
        unique_ips = set(ips)
        num_unique_ips = len(unique_ips)
        
        # Count number of errors (e.g., SERVFAIL, timeout, etc.)
        error_count = sum(1 for ip in ips if "SERVFAIL" in ip or "timeout" in ip or "NXDOMAIN" in ip)

        suspicious = int(group['Suspicious'].any())

        features.append({
            'Domain': domain,
            'Num_Unique_IPs': num_unique_ips,
            'Error_Count': error_count,
            'Num_DNS_Servers': len(set(dns_servers)),
        })
        labels.append(suspicious)

    feature_df = pd.DataFrame(features)
    return feature_df, labels
