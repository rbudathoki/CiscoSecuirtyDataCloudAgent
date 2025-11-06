# Cisco Security Cloud - Sample Data Generator

This directory contains comprehensive data generation scripts for Cisco Security products telemetry, alerts, and customer support tracking.

## 📊 Generated Data Overview

### Database Schema: `CISCO_SECURITY_CLOUD.TELEMETRY`

The scripts generate a complete security operations dataset with the following tables:

| Table | Records | Description |
|-------|---------|-------------|
| **CUSTOMERS** | 10 | Major enterprise customers (Snowflake, Microsoft, Google, etc.) |
| **PRODUCTS** | 10 | Cisco security products (Firewall, Endpoint, Email, etc.) |
| **CUSTOMER_DEPLOYMENTS** | ~70 | Product deployments across customers |
| **TELEMETRY_EVENTS** | 10,000 | Security telemetry data with network traffic and threats |
| **SECURITY_ALERTS** | ~2,000 | Security alerts generated from threat detections |
| **SUPPORT_CASES** | ~2,500 | Customer support cases linked to alerts |

### Analytical Views

- **VW_CUSTOMER_HEALTH** - Customer health metrics and alert counts
- **VW_PRODUCT_METRICS** - Product performance and deployment statistics
- **VW_ACTIVE_THREATS** - Real-time view of active security threats

## 🚀 Quick Start

### Option 1: SQL Script (Direct Execution in Snowflake)

1. **Login to Snowflake** via SnowSQL or Web UI
2. **Execute the script**:
   ```bash
   snowsql -f generate_cisco_security_data.sql
   ```
   Or copy/paste into Snowflake worksheet

3. **Query the data**:
   ```sql
   USE DATABASE CISCO_SECURITY_CLOUD;
   USE SCHEMA TELEMETRY;
   
   SELECT * FROM VW_CUSTOMER_HEALTH;
   ```

### Option 2: Python Script (Programmatic Generation)

1. **Install dependencies**:
   ```bash
   pip install snowflake-connector-python pandas faker
   ```

2. **Set environment variables**:
   ```bash
   export SNOWFLAKE_USER="your_username"
   export SNOWFLAKE_PASSWORD="your_password"
   export SNOWFLAKE_ACCOUNT="your_account"
   export SNOWFLAKE_WAREHOUSE="COMPUTE_WH"
   ```

3. **Run the script**:
   ```bash
   python generate_cisco_security_data.py
   ```

## 📋 Data Details

### 1. Customers (10 Records)

Premium enterprise customers across various industries:

- **Snowflake** - Cloud Data Platform (Platinum Tier)
- **Microsoft** - Technology (Platinum Tier)
- **Google** - Technology (Platinum Tier)
- **Amazon** - E-Commerce & Cloud (Platinum Tier)
- **Meta** - Social Media (Gold Tier)
- **Netflix** - Streaming (Gold Tier)
- **Tesla** - Automotive (Gold Tier)
- **Salesforce** - CRM Software (Platinum Tier)
- **Adobe** - Software (Gold Tier)
- **Oracle** - Database & Cloud (Platinum Tier)

Each customer includes:
- Industry classification
- Company size (Enterprise/Large)
- Geographic region
- Contract dates
- Service tier

### 2. Cisco Security Products (10 Products)

Comprehensive security product portfolio:

1. **Cisco Secure Firewall** (v7.4.1) - Network Security
2. **Cisco Secure Endpoint** (v8.2.3) - Endpoint Security
3. **Cisco Secure Email** (v15.5.0) - Email Security
4. **Cisco Umbrella** (v3.8.2) - Cloud Security
5. **Cisco SecureX** (v2.9.1) - Security Platform
6. **Cisco Duo Security** (v4.5.6) - Identity & Access
7. **Cisco Secure Workload** (v3.7.4) - Application Security
8. **Cisco Secure Malware Analytics** (v6.2.8) - Threat Intelligence
9. **Cisco Secure Network Analytics** (v7.3.5) - Network Visibility
10. **Cisco Secure Web Appliance** (v14.5.2) - Web Security

### 3. Telemetry Events (10,000 Records)

Rich telemetry data simulating real-world security events:

**Event Types:**
- Connection Attempts
- File Transfers
- Authentication Events
- DNS Queries
- HTTP/HTTPS Requests
- Email Scans
- Malware Scans
- Firewall Blocks
- VPN Connections
- Policy Violations

**Severity Levels:**
- Critical (~20%)
- High (~20%)
- Medium (~20%)
- Low (~40%)

**Threat Detection:**
- 20% of events contain detected threats
- Various threat types: Ransomware, Trojans, Malware, Phishing, etc.

**Data Points per Event:**
- Source/Destination IPs
- Protocol and Port
- Bytes/Packets sent/received
- User and Device information
- Geographic location
- Action taken (Blocked, Quarantined, Allowed, etc.)

### 4. Security Alerts (~2,000 Records)

Automated alerts generated from threats:

**Alert Types:**
- Malware Detection
- Intrusion Attempts
- Data Exfiltration
- Suspicious Activity
- Policy Violations
- Anomaly Detection

**Threat Categories:**
- Ransomware (e.g., Lockbit)
- Trojans
- Phishing
- Backdoors
- Cryptominers
- Spyware
- Botnet Communications

**Alert Status:**
- Open
- In Progress
- Resolved
- False Positive
- Closed

### 5. Support Cases (~2,500 Records)

Customer support tickets linked to security incidents:

**Case Categories:**
- Security Incidents (from alerts)
- Configuration Issues
- Performance Problems
- Feature Requests
- Technical Questions
- Bug Reports
- Integration Issues
- Training Requests

**Priority Levels:**
- Critical (immediate response)
- High (1-hour SLA)
- Medium (4-hour SLA)
- Low (24-hour SLA)

**Case Lifecycle:**
- Created date
- Last updated
- Resolved date
- Resolution notes
- Customer satisfaction scores (3-5 stars)
- Assigned engineer

## 📊 Sample Queries

### Query 1: Customer Health Overview
```sql
SELECT * FROM VW_CUSTOMER_HEALTH 
ORDER BY critical_alerts_count DESC;
```

### Query 2: Snowflake's Top Threats
```sql
SELECT 
    te.threat_name,
    COUNT(*) AS threat_count,
    p.product_name
FROM TELEMETRY_EVENTS te
JOIN PRODUCTS p ON te.product_id = p.product_id
JOIN CUSTOMERS c ON te.customer_id = c.customer_id
WHERE c.customer_name = 'Snowflake' 
  AND te.threat_detected = TRUE
GROUP BY te.threat_name, p.product_name
ORDER BY threat_count DESC;
```

### Query 3: Microsoft's Critical Support Cases
```sql
SELECT 
    sc.case_number,
    sc.case_title,
    sc.case_priority,
    sc.case_status,
    sc.created_date,
    sc.assigned_engineer,
    p.product_name
FROM SUPPORT_CASES sc
JOIN CUSTOMERS c ON sc.customer_id = c.customer_id
JOIN PRODUCTS p ON sc.product_id = p.product_id
WHERE c.customer_name = 'Microsoft' 
  AND sc.case_priority = 'Critical'
ORDER BY sc.created_date DESC;
```

### Query 4: Google's Recent Alerts
```sql
SELECT 
    sa.alert_timestamp,
    sa.alert_severity,
    sa.alert_title,
    sa.threat_category,
    sa.alert_status,
    p.product_name
FROM SECURITY_ALERTS sa
JOIN CUSTOMERS c ON sa.customer_id = c.customer_id
JOIN PRODUCTS p ON sa.product_id = p.product_id
WHERE c.customer_name = 'Google'
ORDER BY sa.alert_timestamp DESC
LIMIT 20;
```

### Query 5: Product Effectiveness Analysis
```sql
SELECT 
    product_name,
    product_category,
    deployment_count,
    threats_detected,
    total_alerts,
    ROUND(threats_detected::FLOAT / NULLIF(total_events, 0) * 100, 2) AS threat_detection_rate_pct
FROM VW_PRODUCT_METRICS
ORDER BY threats_detected DESC;
```

### Query 6: Threat Analysis by Severity
```sql
SELECT 
    c.customer_name,
    sa.alert_severity,
    COUNT(*) AS alert_count,
    COUNT(DISTINCT sc.case_id) AS cases_created
FROM SECURITY_ALERTS sa
JOIN CUSTOMERS c ON sa.customer_id = c.customer_id
LEFT JOIN SUPPORT_CASES sc ON sa.alert_id = sc.alert_id
GROUP BY c.customer_name, sa.alert_severity
ORDER BY c.customer_name, 
         CASE sa.alert_severity 
             WHEN 'Critical' THEN 1 
             WHEN 'High' THEN 2 
             WHEN 'Medium' THEN 3 
             ELSE 4 
         END;
```

### Query 7: Support Case Resolution Performance
```sql
SELECT 
    c.customer_name,
    COUNT(sc.case_id) AS total_cases,
    AVG(DATEDIFF(hour, sc.created_date, sc.resolved_date)) AS avg_resolution_hours,
    AVG(sc.customer_satisfaction_score) AS avg_satisfaction,
    COUNT(CASE WHEN sc.case_status IN ('New', 'In Progress') THEN 1 END) AS open_cases
FROM SUPPORT_CASES sc
JOIN CUSTOMERS c ON sc.customer_id = c.customer_id
GROUP BY c.customer_name
ORDER BY avg_satisfaction DESC;
```

### Query 8: Network Traffic Analysis
```sql
SELECT 
    te.protocol,
    te.severity,
    COUNT(*) AS event_count,
    SUM(te.bytes_sent + te.bytes_received) / 1024 / 1024 AS total_mb,
    COUNT(CASE WHEN te.threat_detected THEN 1 END) AS threats_found
FROM TELEMETRY_EVENTS te
GROUP BY te.protocol, te.severity
ORDER BY threats_found DESC, event_count DESC;
```

### Query 9: Real-Time Threat Dashboard
```sql
SELECT 
    c.customer_name,
    p.product_name,
    sa.alert_severity,
    sa.threat_category,
    sa.alert_title,
    sa.alert_status,
    sa.assigned_to,
    DATEDIFF(minute, sa.alert_timestamp, CURRENT_TIMESTAMP()) AS minutes_since_alert
FROM SECURITY_ALERTS sa
JOIN CUSTOMERS c ON sa.customer_id = c.customer_id
JOIN PRODUCTS p ON sa.product_id = p.product_id
WHERE sa.alert_status IN ('Open', 'In Progress')
  AND sa.alert_severity IN ('Critical', 'High')
ORDER BY sa.alert_timestamp DESC;
```

### Query 10: Customer Telemetry Volume Trends
```sql
SELECT 
    c.customer_name,
    DATE_TRUNC('day', te.event_timestamp) AS event_date,
    COUNT(*) AS events_count,
    COUNT(CASE WHEN te.threat_detected THEN 1 END) AS threats_count,
    SUM(te.bytes_sent + te.bytes_received) / 1024 / 1024 / 1024 AS total_gb
FROM TELEMETRY_EVENTS te
JOIN CUSTOMERS c ON te.customer_id = c.customer_id
GROUP BY c.customer_name, DATE_TRUNC('day', te.event_timestamp)
ORDER BY event_date DESC, threats_count DESC;
```

## 🔧 Customization

### Adjust Number of Events

**SQL Script:**
```sql
-- Change the ROWCOUNT parameter in the GENERATOR function
TABLE(GENERATOR(ROWCOUNT => 50000))  -- Generate 50,000 events
```

**Python Script:**
```python
# Change the num_events parameter
generator.generate_telemetry_events(num_events=50000)
```

### Add More Customers

Edit the customer insert statements to add your own organizations.

### Modify Threat Types

Update the threat_names array with your specific threat scenarios.

## 📈 Use Cases

1. **Security Operations Center (SOC) Training**
   - Train analysts on threat identification
   - Practice incident response procedures

2. **Dashboard Development**
   - Build executive security dashboards
   - Create operational metrics views

3. **Analytics & Reporting**
   - Customer health scoring
   - Product effectiveness analysis
   - Threat trend analysis

4. **Machine Learning & AI**
   - Train anomaly detection models
   - Build predictive threat models
   - Optimize alert prioritization

5. **Integration Testing**
   - Test SIEM integrations
   - Validate security orchestration workflows
   - API development and testing

## 🛠️ Requirements

### For SQL Script:
- Snowflake account with CREATE privileges
- Warehouse with sufficient compute resources

### For Python Script:
```txt
snowflake-connector-python>=3.0.0
pandas>=1.5.0
faker>=18.0.0
```

## 📝 Notes

- All data is **synthetic** and generated for demonstration purposes
- Timestamps are randomized within the last 90 days
- IP addresses use realistic public/private ranges
- Threat names are based on real malware families but data is fictitious
- Customer satisfaction scores range from 3-5 stars

## 🔒 Security Considerations

- **Never use real customer data** in development/test environments
- This synthetic data is for **non-production use only**
- Follow your organization's data governance policies
- Sanitize any queries before sharing externally

## 📞 Support

For questions or issues with the data generation scripts:
1. Check Snowflake connection parameters
2. Verify warehouse is running
3. Ensure sufficient privileges for CREATE DATABASE/SCHEMA/TABLE
4. Review Snowflake query history for error details

## 📄 License

This sample data generation code is provided as-is for demonstration purposes.

---

**Generated by:** Cisco Security Cloud Data Generator  
**Version:** 1.0  
**Last Updated:** November 2024


