# dns_query_tool/dns_query.py
import dns.resolver
import pandas as pd
import os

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
        answer = resolver.resolve(domain, 'A')
        return [rdata.to_text() for rdata in answer]
    except Exception as e:
        return [str(e)]

# Main function to run queries across multiple DNS servers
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

# Save results to CSV
def save_results(results, output_file):
    # Flatten the response for easy CSV storage
    rows = []
    for result in results:
        for ip in result["Responses"]:
            rows.append({
                "Domain": result["Domain"],
                "DNS_Server": result["DNS_Server"],
                "DNS_IP": result["DNS_IP"],
                "Response_IP": ip
            })
    df = pd.DataFrame(rows)
    df.to_csv(output_file, index=False)
    print(f"Results saved to {output_file}")

# Analyze if responses are suspicious
def analyze_responses(results):
    ip_sets = []
    for result in results:
        ip_sets.append(set(result["Responses"]))
    
    # Compare the sets: if they differ -> possible cloaking
    suspicious = False
    for i in range(len(ip_sets)):
        for j in range(i + 1, len(ip_sets)):
            if ip_sets[i] != ip_sets[j]:
                suspicious = True
                break
    
    return suspicious

# Scan multiple domains
def scan_domains(domains):
    for domain in domains:
        print(f"\nScanning domain: {domain}")
        results = run_queries(domain)
        
        # Show the results
        for result in results:
            print(f"  {result['DNS_Server']} ({result['DNS_IP']}): {result['Responses']}")
        
        # Save to datasets/
        output_path = os.path.join("datasets", f"{domain.replace('.', '_')}_dns_results.csv")
        save_results(results, output_path)
        
        # Analyze for suspicious behavior
        if analyze_responses(results):
            print(f"⚠️ Suspicious DNS behavior detected for domain: {domain}")
        else:
            print(f"✅ No suspicious DNS behavior detected for domain: {domain}")

if __name__ == "__main__":
    # List of domains to scan
    domains = [
        "example.com",
        "wikipedia.org",
        "google.com"
    ]
    scan_domains(domains)
