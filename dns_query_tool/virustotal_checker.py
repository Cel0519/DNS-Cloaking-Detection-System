import requests
import time
import csv

API_KEY = '34852458d319ab85f9e63788a96d305b5401c6456ec5625dd5bb39f3a4c7a04a'  # Replace this with your actual key
HEADERS = {'x-apikey': API_KEY}

def scan_domain(domain):
    url = f"https://www.virustotal.com/api/v3/domains/{domain}"
    response = requests.get(url, headers=HEADERS)

    if response.status_code == 200:
        stats = response.json()['data']['attributes']['last_analysis_stats']
        return {
            "domain": domain,
            "malicious": stats.get("malicious", 0),
            "suspicious": stats.get("suspicious", 0),
            "harmless": stats.get("harmless", 0),
            "undetected": stats.get("undetected", 0)
        }
    else:
        return {"domain": domain, "error": response.text}

def read_domains(file_path):
    with open(file_path, 'r') as f:
        return [line.strip() for line in f if line.strip()]

def save_to_csv(results, file_path):
    fieldnames = ["domain", "malicious", "suspicious", "harmless", "undetected"]
    with open(file_path, "w", newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for result in results:
            writer.writerow(result)

if __name__ == "__main__":
    domains = read_domains("datasets/domains_to_scan.txt")
    results = []

    for domain in domains:
        print(f"Scanning {domain}...")
        result = scan_domain(domain)
        print(result)
        results.append(result)
        time.sleep(15)  # Respect VirusTotal API rate limit

    save_to_csv(results, "datasets/virustotal_results.csv")
    print("✅ All results saved to virustotal_results.csv")
