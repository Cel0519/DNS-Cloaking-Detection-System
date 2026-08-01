# DNS Cloaking Detection System

Authors: Celest Kester Bernard\[111394794\] & Disha Srinivasa \[111536757\]    
Course: CSCI 5742 – Cybersecurity Programming and Analytics    
Instructor:Prof. Haadi Jaffarian 

**Project Overview**

This project implements a DNS Cloaking Detection System using Python, Machine Learning, Elasticsearch, and Kibana.

The system:

\- Queries multiple public DNS servers for a list of domains  
\- Analyzes discrepancies in DNS responses  
\- Detects potential DNS cloaking attacks by comparing unique responses  
\- Stores scan results in Elasticsearch  
\- Visualizes suspicious domains in a Kibana dashboard

It provides a pipeline from data collection to detection and visualization for security monitoring.

---

**Project Structure**

dns-cloaking-project/  
 ├── dns\_query\_tool/  
 │ ├── dns\_query.py  
 │ └── bulk\_scan.py  
 ├── ml\_classifier/  
 │ ├── feature\_extraction.py  
 │ └── model\_training.py  
 ├── dashboard\_monitoring/  
 │ └── elasticsearch\_upload.py  
 ├── datasets/  
 │ ├── domains\_to\_scan.txt  
 │ └── bulk\_dns\_results.csv  
 ├── docker-compose.yml  
 ├── requirements.txt  
 ├── README.md  
 └── venv/ (optional, virtual environment)

---

**Requirements**

Make sure you have the following installed:

- Python 3.8+  
- pip  
- Docker Desktop  
- Git (optional)

Python packages:

- **bash**  
- pip install \-r requirements.txt

Packages used:

* dnspython

* pandas

* numpy

* scikit-learn

* elasticsearch

* docker (external)

---

**Setup Instructions**

### **Step-1:- Set up Python virtual environment** 

* To setup the environment

  python \-m venv venv


* For activating the environment

  venv\\Scripts\\activate   (On a Windows interface)

  source venv/bin/activate   (On a Mac/Linux interface)


* Then install dependencies:

  pip install \-r requirements.txt

---

### **Step-2:- Run Docker (Elasticsearch \+ Kibana)**

i. Ensure Docker Desktop is running.

ii. Start services:  docker-compose up

iii. Wait 2–3 minutes for Elasticsearch & Kibana to initialize.

Test:

* Elasticsearch → [http://localhost:9200](http://localhost:9200/)

* Kibana → [http://localhost:5601](http://localhost:5601)

---

**Step-3:- Execution of the Interface**

**I. Bulk DNS Scan**

* Update the list of domains inside:

  datasets/domains\_to\_scan.txt

* Run the bulk scan:

  python dns\_query\_tool/bulk\_scan.py

* Scan results saved as:

  datasets/bulk\_dns\_results.csv

### **II. Upload results to Elasticsearch**

python dashboard\_monitoring/elasticsearch\_upload.py

 	Data is uploaded under Elasticsearch index:  dns\_cloaking\_results

### **III. Train Machine Learning Model (optional)**

python ml\_classifier/model\_training.py

   Prints a classification report of suspicious detection.

### **IV. View Dashboard**

### Open Kibana in browser:

[http://localhost:5601](http://localhost:5601)

Navigate to:

* Discover → dns\_cloaking\_results

* Dashboard → DNS Cloaking Monitoring Dashboard (created visualization)

Explore charts, tables, filters.

---

**Kibana Visualizations**

Included visualizations:

* Pie Chart → Suspicious vs Normal domains

* Bar Chart → Unique response IPs per domain

* Data Table → Domain \+ Suspicious flag

* Data Table → Domain \+ DNS Server \+ Response IP

* Dashboard → Combines all visualizations for monitoring

---

**Notes**

* Default index name → dns\_cloaking\_results

* Make sure ports 9200 and 5601 are not blocked

* Logs available via docker-compose logs

* New scans will automatically appear on dashboard after upload

---

**Testing**

Sample test domains provided in datasets/domains\_to\_scan.txt

Add any domains → rerun scanner → upload → dashboard auto-updates.

---

## **References**

* dnspython documentation

* Elasticsearch official docs

* Kibana official docs

* Public DNS servers (Google, Cloudflare, Quad9)

---

## **Future Work**

* Add GeoIP mapping of response IPs

* Integrate automated alerts via Kibana or Elastic Watcher

* Expand DNS query types (CNAME, MX, TXT records)  
  ---

