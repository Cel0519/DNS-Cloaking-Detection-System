# dns_query_tool/bulk_scan.py
import dns.resolver
import pandas as pd
import os
import time

# List of public DNS servers
dns_servers = {
    "GoogleDNS": "8.8.8.8",
    "CloudflareDNS": "1.1.1.1",
    "Quad9DNS": "9.9.9.9"
}

# Function to query a domain with a given resolver
def query_dns(domain, resolver_ip):
    resolver = dns.resolver.Resolver()
    resolver.nameservers = [resolver_ip]
    try:
        answer = resolver.resolve(domain, 'A', lifetime=5)  # 5s timeout
        return [rdata.to_text() for rdata in answer]
    except Exception as e:
        return [str(e)]

# Query a domain across all DNS servers
def run_queries(domain):
    results = []
    for server_name, server_ip in dns_servers.items():
        response = query_dns(domain, server_ip)
        results.append({
            "Domain": domain,
            "DNS_Server": server_name,
            "DNS_IP": server_ip,
            "Responses": response
        })
    return results

# Analyze if responses differ across DNS servers
def analyze_responses(results):
    ip_sets = []
    for result in results:
        ip_sets.append(set(result["Responses"]))
    
    suspicious = False
    for i in range(len(ip_sets)):
        for j in range(i + 1, len(ip_sets)):
            if ip_sets[i] != ip_sets[j]:
                suspicious = True
                break
    return suspicious

# Save all collected results in one CSV
def save_all_results(all_rows, output_file):
    df = pd.DataFrame(all_rows)
    df.to_csv(output_file, index=False)
    print(f"\nAll scan results saved to {output_file}")

# Main function
def bulk_scan(domains_file, output_file):
    if not os.path.exists(domains_file):
        print(f"Domain list file '{domains_file}' not found!")
        return

    with open(domains_file, 'r') as f:
        domains = [line.strip() for line in f if line.strip()]
    
    all_rows = []

    for idx, domain in enumerate(domains):
        print(f"\n[{idx+1}/{len(domains)}] Scanning domain: {domain}")
        results = run_queries(domain)

        suspicious = analyze_responses(results)

        for result in results:
            for ip in result["Responses"]:
                all_rows.append({
                    "Domain": result["Domain"],
                    "DNS_Server": result["DNS_Server"],
                    "DNS_IP": result["DNS_IP"],
                    "Response_IP": ip,
                    "Suspicious": suspicious
                })

        time.sleep(0.5)  # Small delay to avoid overloading

    save_all_results(all_rows, output_file)

if __name__ == "__main__":
    domains_file = "datasets/domains_to_scan.txt"
    output_file = "datasets/bulk_dns_results.csv"
    bulk_scan(domains_file, output_file)
