# 🚀 Quick Start Guide - Cisco Security Telemetry Data

## 📦 What You Have

I've generated a complete data generation system for Cisco Security products with:

### Files Created:
1. **generate_cisco_security_data.sql** - SQL script (direct Snowflake execution)
2. **generate_cisco_security_data.py** - Python script (programmatic generation)
3. **query_customer_data.py** - Analysis and query tool
4. **requirements.txt** - Python dependencies
5. **README_DATA_GENERATION.md** - Comprehensive documentation
6. **config_example.env** - Configuration template

### Sample Data Generated:
- **10 Customers** (Snowflake, Microsoft, Google, Amazon, Meta, Netflix, Tesla, Salesforce, Adobe, Oracle)
- **10 Cisco Security Products** (Firewall, Endpoint, Email, Umbrella, SecureX, Duo, etc.)
- **~70 Product Deployments** across customers
- **10,000 Telemetry Events** with security data
- **~2,000 Security Alerts** from threat detections
- **~2,500 Support Cases** linked to alerts and products

---

## ⚡ Fastest Way to Get Started

### Option 1: Direct SQL Execution (Recommended)

1. **Login to Snowflake** (Web UI or SnowSQL)

2. **Copy and paste** the entire `generate_cisco_security_data.sql` file

3. **Execute** - It will create:
   ```
   Database: CISCO_SECURITY_CLOUD
   Schema: TELEMETRY
   Tables: CUSTOMERS, PRODUCTS, CUSTOMER_DEPLOYMENTS, TELEMETRY_EVENTS, SECURITY_ALERTS, SUPPORT_CASES
   Views: VW_CUSTOMER_HEALTH, VW_PRODUCT_METRICS, VW_ACTIVE_THREATS
   ```

4. **Query the data**:
   ```sql
   USE DATABASE CISCO_SECURITY_CLOUD;
   USE SCHEMA TELEMETRY;
   
   -- View all customers with health metrics
   SELECT * FROM VW_CUSTOMER_HEALTH;
   
   -- View Snowflake's data
   SELECT * FROM CUSTOMERS WHERE customer_name = 'Snowflake';
   ```

### Option 2: Python Script

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set environment variables**:
   ```bash
   export SNOWFLAKE_USER="your_username"
   export SNOWFLAKE_PASSWORD="your_password"
   export SNOWFLAKE_ACCOUNT="your_account"
   ```

3. **Run the generator**:
   ```bash
   python generate_cisco_security_data.py
   ```

---

## 🔍 Example Queries for Key Customers

### Snowflake - Customer Analysis

```sql
-- Snowflake's Overview
SELECT 
    c.customer_name,
    c.tier,
    c.region,
    COUNT(DISTINCT cd.deployment_id) AS deployments,
    COUNT(DISTINCT sa.alert_id) AS total_alerts,
    COUNT(DISTINCT CASE WHEN sa.alert_severity = 'Critical' THEN sa.alert_id END) AS critical_alerts
FROM CUSTOMERS c
LEFT JOIN CUSTOMER_DEPLOYMENTS cd ON c.customer_id = cd.customer_id
LEFT JOIN SECURITY_ALERTS sa ON c.customer_id = sa.customer_id
WHERE c.customer_name = 'Snowflake'
GROUP BY c.customer_name, c.tier, c.region;

-- Snowflake's Top Threats
SELECT 
    te.threat_name,
    COUNT(*) AS occurrences,
    p.product_name
FROM TELEMETRY_EVENTS te
JOIN PRODUCTS p ON te.product_id = p.product_id
JOIN CUSTOMERS c ON te.customer_id = c.customer_id
WHERE c.customer_name = 'Snowflake' 
  AND te.threat_detected = TRUE
GROUP BY te.threat_name, p.product_name
ORDER BY occurrences DESC;

-- Snowflake's Support Cases
SELECT 
    sc.case_number,
    sc.case_priority,
    sc.case_status,
    sc.case_title,
    sc.created_date
FROM SUPPORT_CASES sc
JOIN CUSTOMERS c ON sc.customer_id = c.customer_id
WHERE c.customer_name = 'Snowflake'
ORDER BY sc.created_date DESC
LIMIT 10;
```

### Microsoft - Customer Analysis

```sql
-- Microsoft's Security Posture
SELECT 
    p.product_name,
    COUNT(DISTINCT te.event_id) AS events,
    COUNT(CASE WHEN te.threat_detected THEN 1 END) AS threats,
    COUNT(DISTINCT sa.alert_id) AS alerts
FROM TELEMETRY_EVENTS te
JOIN PRODUCTS p ON te.product_id = p.product_id
JOIN CUSTOMERS c ON te.customer_id = c.customer_id
LEFT JOIN SECURITY_ALERTS sa ON te.event_id = sa.event_id
WHERE c.customer_name = 'Microsoft'
GROUP BY p.product_name
ORDER BY threats DESC;

-- Microsoft's Critical Alerts
SELECT 
    sa.alert_timestamp,
    sa.threat_category,
    sa.alert_title,
    sa.alert_status,
    sa.assigned_to
FROM SECURITY_ALERTS sa
JOIN CUSTOMERS c ON sa.customer_id = c.customer_id
WHERE c.customer_name = 'Microsoft'
  AND sa.alert_severity = 'Critical'
ORDER BY sa.alert_timestamp DESC;
```

### Google - Customer Analysis

```sql
-- Google's Deployment Summary
SELECT 
    p.product_name,
    p.product_category,
    cd.license_count,
    cd.deployment_date,
    cd.deployment_status
FROM CUSTOMER_DEPLOYMENTS cd
JOIN PRODUCTS p ON cd.product_id = p.product_id
JOIN CUSTOMERS c ON cd.customer_id = c.customer_id
WHERE c.customer_name = 'Google'
ORDER BY cd.deployment_date DESC;

-- Google's Recent Security Events
SELECT 
    te.event_timestamp,
    te.event_type,
    te.severity,
    te.threat_name,
    te.action_taken,
    p.product_name
FROM TELEMETRY_EVENTS te
JOIN PRODUCTS p ON te.product_id = p.product_id
JOIN CUSTOMERS c ON te.customer_id = c.customer_id
WHERE c.customer_name = 'Google'
  AND te.threat_detected = TRUE
ORDER BY te.event_timestamp DESC
LIMIT 20;
```

---

## 🔧 Using the Query Tool

The `query_customer_data.py` script provides an easy way to analyze customer data:

```bash
# Analyze specific customer
python query_customer_data.py --customer "Snowflake"
python query_customer_data.py --customer "Microsoft"
python query_customer_data.py --customer "Google"

# View all customers summary
python query_customer_data.py --all
```

**Output includes:**
- Customer overview and contract details
- Product deployments
- Threat and alert summary
- Recent security alerts
- Support case statistics
- Product effectiveness analysis

---

## 📊 Key Views for Analysis

### VW_CUSTOMER_HEALTH
Complete health dashboard for all customers:
```sql
SELECT * FROM VW_CUSTOMER_HEALTH 
ORDER BY critical_alerts_count DESC;
```

### VW_PRODUCT_METRICS
Product performance across all deployments:
```sql
SELECT * FROM VW_PRODUCT_METRICS 
ORDER BY threats_detected DESC;
```

### VW_ACTIVE_THREATS
Real-time view of active security threats:
```sql
SELECT * FROM VW_ACTIVE_THREATS 
LIMIT 20;
```

---

## 📈 Common Analysis Scenarios

### 1. Customer Comparison

```sql
SELECT 
    c.customer_name,
    c.tier,
    COUNT(DISTINCT cd.deployment_id) AS products_deployed,
    COUNT(DISTINCT sa.alert_id) AS total_alerts,
    COUNT(DISTINCT CASE WHEN sa.alert_severity = 'Critical' THEN sa.alert_id END) AS critical_alerts,
    COUNT(DISTINCT sc.case_id) AS support_cases,
    AVG(sc.customer_satisfaction_score) AS avg_satisfaction
FROM CUSTOMERS c
LEFT JOIN CUSTOMER_DEPLOYMENTS cd ON c.customer_id = cd.customer_id
LEFT JOIN SECURITY_ALERTS sa ON c.customer_id = sa.customer_id
LEFT JOIN SUPPORT_CASES sc ON c.customer_id = sc.customer_id
WHERE c.customer_name IN ('Snowflake', 'Microsoft', 'Google')
GROUP BY c.customer_name, c.tier
ORDER BY critical_alerts DESC;
```

### 2. Threat Trend Analysis

```sql
SELECT 
    DATE_TRUNC('day', te.event_timestamp) AS day,
    c.customer_name,
    COUNT(CASE WHEN te.threat_detected THEN 1 END) AS threats_detected,
    COUNT(DISTINCT sa.alert_id) AS alerts_generated
FROM TELEMETRY_EVENTS te
JOIN CUSTOMERS c ON te.customer_id = c.customer_id
LEFT JOIN SECURITY_ALERTS sa ON te.event_id = sa.event_id
WHERE c.customer_name IN ('Snowflake', 'Microsoft', 'Google')
GROUP BY DATE_TRUNC('day', te.event_timestamp), c.customer_name
ORDER BY day DESC, threats_detected DESC;
```

### 3. Product ROI Analysis

```sql
SELECT 
    c.customer_name,
    p.product_name,
    cd.license_count,
    COUNT(DISTINCT te.event_id) AS events_processed,
    COUNT(CASE WHEN te.threat_detected THEN 1 END) AS threats_blocked,
    ROUND(COUNT(CASE WHEN te.threat_detected THEN 1 END)::FLOAT / cd.license_count, 2) AS threats_per_license
FROM CUSTOMER_DEPLOYMENTS cd
JOIN CUSTOMERS c ON cd.customer_id = c.customer_id
JOIN PRODUCTS p ON cd.product_id = p.product_id
LEFT JOIN TELEMETRY_EVENTS te ON cd.deployment_id = te.deployment_id
WHERE c.customer_name IN ('Snowflake', 'Microsoft', 'Google')
GROUP BY c.customer_name, p.product_name, cd.license_count
HAVING COUNT(CASE WHEN te.threat_detected THEN 1 END) > 0
ORDER BY threats_per_license DESC;
```

### 4. Support Case Performance

```sql
SELECT 
    c.customer_name,
    sc.case_priority,
    COUNT(*) AS case_count,
    AVG(DATEDIFF(hour, sc.created_date, sc.resolved_date)) AS avg_resolution_hours,
    AVG(sc.customer_satisfaction_score) AS avg_satisfaction,
    COUNT(CASE WHEN sc.case_status IN ('New', 'In Progress') THEN 1 END) AS open_cases
FROM SUPPORT_CASES sc
JOIN CUSTOMERS c ON sc.customer_id = c.customer_id
WHERE c.customer_name IN ('Snowflake', 'Microsoft', 'Google')
GROUP BY c.customer_name, sc.case_priority
ORDER BY c.customer_name, 
         CASE sc.case_priority 
             WHEN 'Critical' THEN 1 
             WHEN 'High' THEN 2 
             WHEN 'Medium' THEN 3 
             ELSE 4 
         END;
```

---

## 🎯 Next Steps

1. **Execute the SQL script** to generate the data
2. **Run sample queries** for Snowflake, Microsoft, and Google
3. **Use the query tool** for detailed customer analysis
4. **Build dashboards** using the views
5. **Integrate with your security tools** (SIEM, orchestration platforms)

---

## 📞 Need Help?

- **Configuration issues**: Check `config_example.env` for proper setup
- **Query examples**: See `README_DATA_GENERATION.md`
- **Python script**: Review requirements in `requirements.txt`

---

## 🎉 You're Ready!

All the sample data is ready to be generated with realistic:
- ✅ Customer profiles (Snowflake, Microsoft, Google, etc.)
- ✅ Security product deployments
- ✅ Telemetry events and network traffic
- ✅ Threat detections and security alerts
- ✅ Customer support cases with resolution tracking

**Just run the SQL script and start querying!** 🚀


