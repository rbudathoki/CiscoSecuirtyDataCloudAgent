-- ================================================================
-- Cisco Security Products - Sample Data Generation Script
-- ================================================================
-- This script creates tables and populates them with sample data for:
-- 1. Customers (Snowflake, Microsoft, Google, etc.)
-- 2. Cisco Security Products
-- 3. Customer Product Deployments
-- 4. Telemetry Data
-- 5. Security Alerts
-- 6. Support Cases
-- ================================================================

-- Create Database and Schema
CREATE DATABASE IF NOT EXISTS CISCO_SECURITY_CLOUD;
USE DATABASE CISCO_SECURITY_CLOUD;
CREATE SCHEMA IF NOT EXISTS TELEMETRY;
USE SCHEMA TELEMETRY;

-- ================================================================
-- TABLE 1: CUSTOMERS
-- ================================================================
CREATE OR REPLACE TABLE CUSTOMERS (
    customer_id STRING PRIMARY KEY,
    customer_name STRING NOT NULL,
    industry STRING,
    company_size STRING,
    region STRING,
    tier STRING,
    contract_start_date DATE,
    contract_end_date DATE,
    created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);

-- Insert Customer Data
INSERT INTO CUSTOMERS (customer_id, customer_name, industry, company_size, region, tier, contract_start_date, contract_end_date)
VALUES
    ('CUST-001', 'Snowflake', 'Cloud Data Platform', 'Enterprise', 'North America', 'Platinum', '2023-01-15', '2026-01-14'),
    ('CUST-002', 'Microsoft', 'Technology', 'Enterprise', 'Global', 'Platinum', '2022-06-01', '2025-05-31'),
    ('CUST-003', 'Google', 'Technology', 'Enterprise', 'Global', 'Platinum', '2023-03-20', '2026-03-19'),
    ('CUST-004', 'Amazon', 'E-Commerce & Cloud', 'Enterprise', 'Global', 'Platinum', '2022-09-10', '2025-09-09'),
    ('CUST-005', 'Meta', 'Social Media', 'Enterprise', 'North America', 'Gold', '2023-07-01', '2026-06-30'),
    ('CUST-006', 'Netflix', 'Streaming', 'Large', 'North America', 'Gold', '2023-02-14', '2026-02-13'),
    ('CUST-007', 'Tesla', 'Automotive', 'Large', 'North America', 'Gold', '2023-05-22', '2026-05-21'),
    ('CUST-008', 'Salesforce', 'CRM Software', 'Enterprise', 'North America', 'Platinum', '2022-11-30', '2025-11-29'),
    ('CUST-009', 'Adobe', 'Software', 'Large', 'North America', 'Gold', '2023-04-18', '2026-04-17'),
    ('CUST-010', 'Oracle', 'Database & Cloud', 'Enterprise', 'Global', 'Platinum', '2022-08-25', '2025-08-24');

-- ================================================================
-- TABLE 2: CISCO SECURITY PRODUCTS
-- ================================================================
CREATE OR REPLACE TABLE PRODUCTS (
    product_id STRING PRIMARY KEY,
    product_name STRING NOT NULL,
    product_category STRING,
    product_version STRING,
    description STRING,
    release_date DATE,
    created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);

-- Insert Cisco Security Products
INSERT INTO PRODUCTS (product_id, product_name, product_category, product_version, description, release_date)
VALUES
    ('PROD-001', 'Cisco Secure Firewall', 'Network Security', 'v7.4.1', 'Next-generation firewall with advanced threat protection', '2023-09-15'),
    ('PROD-002', 'Cisco Secure Endpoint', 'Endpoint Security', 'v8.2.3', 'Advanced endpoint detection and response (EDR)', '2023-08-20'),
    ('PROD-003', 'Cisco Secure Email', 'Email Security', 'v15.5.0', 'Cloud-based email security and threat defense', '2023-07-10'),
    ('PROD-004', 'Cisco Umbrella', 'Cloud Security', 'v3.8.2', 'Cloud-delivered security service (CASB, DNS, SWG)', '2023-10-05'),
    ('PROD-005', 'Cisco SecureX', 'Security Platform', 'v2.9.1', 'Unified security platform and orchestration', '2023-06-30'),
    ('PROD-006', 'Cisco Duo Security', 'Identity & Access', 'v4.5.6', 'Multi-factor authentication and zero trust access', '2023-11-12'),
    ('PROD-007', 'Cisco Secure Workload', 'Application Security', 'v3.7.4', 'Application segmentation and workload protection', '2023-05-18'),
    ('PROD-008', 'Cisco Secure Malware Analytics', 'Threat Intelligence', 'v6.2.8', 'Advanced malware analysis and sandboxing', '2023-08-08'),
    ('PROD-009', 'Cisco Secure Network Analytics', 'Network Visibility', 'v7.3.5', 'Network traffic analysis and threat detection', '2023-09-25'),
    ('PROD-010', 'Cisco Secure Web Appliance', 'Web Security', 'v14.5.2', 'Web security gateway and content filtering', '2023-07-22');

-- ================================================================
-- TABLE 3: CUSTOMER PRODUCT DEPLOYMENTS
-- ================================================================
CREATE OR REPLACE TABLE CUSTOMER_DEPLOYMENTS (
    deployment_id STRING PRIMARY KEY,
    customer_id STRING NOT NULL,
    product_id STRING NOT NULL,
    deployment_date DATE,
    deployment_region STRING,
    license_count INTEGER,
    deployment_status STRING,
    created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP(),
    FOREIGN KEY (customer_id) REFERENCES CUSTOMERS(customer_id),
    FOREIGN KEY (product_id) REFERENCES PRODUCTS(product_id)
);

-- Insert Customer Deployments
INSERT INTO CUSTOMER_DEPLOYMENTS (deployment_id, customer_id, product_id, deployment_date, deployment_region, license_count, deployment_status)
SELECT 
    'DEP-' || LPAD(ROW_NUMBER() OVER (ORDER BY c.customer_id, p.product_id), 4, '0'),
    c.customer_id,
    p.product_id,
    DATEADD(day, UNIFORM(0, 365, RANDOM(12345 + ROW_NUMBER() OVER (ORDER BY c.customer_id))), '2023-01-01'),
    c.region,
    CASE 
        WHEN c.company_size = 'Enterprise' THEN UNIFORM(500, 5000, RANDOM(54321 + ROW_NUMBER() OVER (ORDER BY c.customer_id)))
        WHEN c.company_size = 'Large' THEN UNIFORM(100, 499, RANDOM(11111 + ROW_NUMBER() OVER (ORDER BY c.customer_id)))
        ELSE UNIFORM(50, 99, RANDOM(22222 + ROW_NUMBER() OVER (ORDER BY c.customer_id)))
    END,
    'Active'
FROM CUSTOMERS c
CROSS JOIN PRODUCTS p
WHERE UNIFORM(0, 10, RANDOM(99999 + ROW_NUMBER() OVER (ORDER BY c.customer_id, p.product_id))) > 3;  -- ~70% deployment rate

-- ================================================================
-- TABLE 4: TELEMETRY DATA
-- ================================================================
CREATE OR REPLACE TABLE TELEMETRY_EVENTS (
    event_id STRING PRIMARY KEY,
    deployment_id STRING NOT NULL,
    customer_id STRING NOT NULL,
    product_id STRING NOT NULL,
    event_timestamp TIMESTAMP_NTZ,
    event_type STRING,
    event_category STRING,
    severity STRING,
    source_ip STRING,
    destination_ip STRING,
    protocol STRING,
    port INTEGER,
    bytes_sent BIGINT,
    bytes_received BIGINT,
    packets_sent INTEGER,
    packets_received INTEGER,
    threat_detected BOOLEAN,
    threat_name STRING,
    action_taken STRING,
    user_id STRING,
    device_id STRING,
    geo_location STRING,
    created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);

-- Generate Telemetry Events (10,000 events)
INSERT INTO TELEMETRY_EVENTS 
SELECT 
    'EVT-' || UUID_STRING() AS event_id,
    cd.deployment_id,
    cd.customer_id,
    cd.product_id,
    DATEADD(
        second, 
        UNIFORM(0, 86400 * 90, RANDOM(SEQ8())), 
        '2024-08-01'
    ) AS event_timestamp,
    CASE UNIFORM(1, 10, RANDOM(SEQ8()))
        WHEN 1 THEN 'Connection Attempt'
        WHEN 2 THEN 'File Transfer'
        WHEN 3 THEN 'Authentication'
        WHEN 4 THEN 'DNS Query'
        WHEN 5 THEN 'HTTP Request'
        WHEN 6 THEN 'Email Scan'
        WHEN 7 THEN 'Malware Scan'
        WHEN 8 THEN 'Firewall Block'
        WHEN 9 THEN 'VPN Connection'
        ELSE 'Policy Violation'
    END AS event_type,
    CASE UNIFORM(1, 5, RANDOM(SEQ8()))
        WHEN 1 THEN 'Network Traffic'
        WHEN 2 THEN 'Endpoint Activity'
        WHEN 3 THEN 'Email Activity'
        WHEN 4 THEN 'Web Activity'
        ELSE 'Authentication Activity'
    END AS event_category,
    CASE UNIFORM(1, 10, RANDOM(SEQ8()))
        WHEN 1, 2 THEN 'Critical'
        WHEN 3, 4 THEN 'High'
        WHEN 5, 6 THEN 'Medium'
        ELSE 'Low'
    END AS severity,
    '10.' || UNIFORM(1, 255, RANDOM(SEQ8())) || '.' || UNIFORM(1, 255, RANDOM(SEQ8())) || '.' || UNIFORM(1, 255, RANDOM(SEQ8())) AS source_ip,
    UNIFORM(1, 223, RANDOM(SEQ8())) || '.' || UNIFORM(1, 255, RANDOM(SEQ8())) || '.' || UNIFORM(1, 255, RANDOM(SEQ8())) || '.' || UNIFORM(1, 255, RANDOM(SEQ8())) AS destination_ip,
    CASE UNIFORM(1, 5, RANDOM(SEQ8()))
        WHEN 1 THEN 'TCP'
        WHEN 2 THEN 'UDP'
        WHEN 3 THEN 'ICMP'
        WHEN 4 THEN 'HTTP'
        ELSE 'HTTPS'
    END AS protocol,
    CASE UNIFORM(1, 10, RANDOM(SEQ8()))
        WHEN 1 THEN 80
        WHEN 2 THEN 443
        WHEN 3 THEN 22
        WHEN 4 THEN 3389
        WHEN 5 THEN 25
        WHEN 6 THEN 53
        ELSE UNIFORM(1024, 65535, RANDOM(SEQ8()))
    END AS port,
    UNIFORM(100, 1000000, RANDOM(SEQ8())) AS bytes_sent,
    UNIFORM(100, 1000000, RANDOM(SEQ8())) AS bytes_received,
    UNIFORM(1, 1000, RANDOM(SEQ8())) AS packets_sent,
    UNIFORM(1, 1000, RANDOM(SEQ8())) AS packets_received,
    UNIFORM(0, 10, RANDOM(SEQ8())) <= 2 AS threat_detected,  -- 20% threat detection rate
    CASE WHEN UNIFORM(0, 10, RANDOM(SEQ8())) <= 2
        THEN CASE UNIFORM(1, 8, RANDOM(SEQ8()))
            WHEN 1 THEN 'Trojan.GenericKD'
            WHEN 2 THEN 'Ransomware.Lockbit'
            WHEN 3 THEN 'Malware.Agent'
            WHEN 4 THEN 'Phishing.Email'
            WHEN 5 THEN 'Backdoor.RemoteAccess'
            WHEN 6 THEN 'Cryptominer.Bitcoin'
            WHEN 7 THEN 'Spyware.Keylogger'
            ELSE 'Botnet.C2Communication'
        END
        ELSE NULL
    END AS threat_name,
    CASE UNIFORM(1, 5, RANDOM(SEQ8()))
        WHEN 1 THEN 'Blocked'
        WHEN 2 THEN 'Quarantined'
        WHEN 3 THEN 'Allowed'
        WHEN 4 THEN 'Alerted'
        ELSE 'Logged'
    END AS action_taken,
    'user_' || UNIFORM(1000, 9999, RANDOM(SEQ8())) AS user_id,
    'device_' || UUID_STRING() AS device_id,
    CASE UNIFORM(1, 8, RANDOM(SEQ8()))
        WHEN 1 THEN 'US-West'
        WHEN 2 THEN 'US-East'
        WHEN 3 THEN 'EU-West'
        WHEN 4 THEN 'EU-Central'
        WHEN 5 THEN 'Asia-Pacific'
        WHEN 6 THEN 'Asia-Southeast'
        WHEN 7 THEN 'South America'
        ELSE 'Middle East'
    END AS geo_location,
    CURRENT_TIMESTAMP() AS created_at
FROM 
    CUSTOMER_DEPLOYMENTS cd,
    TABLE(GENERATOR(ROWCOUNT => 10000))
WHERE cd.deployment_status = 'Active';

-- ================================================================
-- TABLE 5: SECURITY ALERTS
-- ================================================================
CREATE OR REPLACE TABLE SECURITY_ALERTS (
    alert_id STRING PRIMARY KEY,
    event_id STRING,
    customer_id STRING NOT NULL,
    product_id STRING NOT NULL,
    alert_timestamp TIMESTAMP_NTZ,
    alert_type STRING,
    alert_severity STRING,
    alert_title STRING,
    alert_description STRING,
    threat_category STRING,
    affected_assets STRING,
    recommended_action STRING,
    alert_status STRING,
    assigned_to STRING,
    resolution_time_minutes INTEGER,
    created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);

-- Generate Security Alerts from Telemetry Events with Threats
INSERT INTO SECURITY_ALERTS
SELECT 
    'ALERT-' || UUID_STRING() AS alert_id,
    te.event_id,
    te.customer_id,
    te.product_id,
    te.event_timestamp AS alert_timestamp,
    CASE UNIFORM(1, 6, RANDOM(SEQ8()))
        WHEN 1 THEN 'Malware Detection'
        WHEN 2 THEN 'Intrusion Attempt'
        WHEN 3 THEN 'Data Exfiltration'
        WHEN 4 THEN 'Suspicious Activity'
        WHEN 5 THEN 'Policy Violation'
        ELSE 'Anomaly Detection'
    END AS alert_type,
    te.severity AS alert_severity,
    'Security Threat: ' || te.threat_name || ' detected on ' || te.source_ip AS alert_title,
    'Threat detected from source IP ' || te.source_ip || ' attempting to connect to ' || 
    te.destination_ip || ' on port ' || te.port || '. Action taken: ' || te.action_taken AS alert_description,
    CASE 
        WHEN te.threat_name LIKE '%Ransomware%' THEN 'Ransomware'
        WHEN te.threat_name LIKE '%Trojan%' THEN 'Trojan'
        WHEN te.threat_name LIKE '%Phishing%' THEN 'Phishing'
        WHEN te.threat_name LIKE '%Malware%' THEN 'Malware'
        WHEN te.threat_name LIKE '%Backdoor%' THEN 'Backdoor'
        WHEN te.threat_name LIKE '%Cryptominer%' THEN 'Cryptominer'
        WHEN te.threat_name LIKE '%Spyware%' THEN 'Spyware'
        ELSE 'Advanced Threat'
    END AS threat_category,
    te.device_id || ', ' || te.user_id AS affected_assets,
    CASE te.severity
        WHEN 'Critical' THEN 'Immediate isolation required. Escalate to security team.'
        WHEN 'High' THEN 'Investigate and contain within 1 hour.'
        WHEN 'Medium' THEN 'Review and apply security patches.'
        ELSE 'Monitor and log for future analysis.'
    END AS recommended_action,
    CASE UNIFORM(1, 10, RANDOM(SEQ8()))
        WHEN 1, 2 THEN 'Open'
        WHEN 3, 4 THEN 'In Progress'
        WHEN 5, 6, 7 THEN 'Resolved'
        WHEN 8 THEN 'False Positive'
        ELSE 'Closed'
    END AS alert_status,
    CASE UNIFORM(1, 5, RANDOM(SEQ8()))
        WHEN 1 THEN 'SOC-Team-Alpha'
        WHEN 2 THEN 'SOC-Team-Beta'
        WHEN 3 THEN 'SOC-Team-Gamma'
        WHEN 4 THEN 'Security-Engineering'
        ELSE 'Incident-Response'
    END AS assigned_to,
    CASE 
        WHEN UNIFORM(1, 10, RANDOM(SEQ8())) <= 7 THEN UNIFORM(15, 480, RANDOM(SEQ8()))  -- Resolved
        ELSE NULL  -- Still open
    END AS resolution_time_minutes,
    CURRENT_TIMESTAMP() AS created_at
FROM TELEMETRY_EVENTS te
WHERE te.threat_detected = TRUE;

-- ================================================================
-- TABLE 6: CUSTOMER SUPPORT CASES
-- ================================================================
CREATE OR REPLACE TABLE SUPPORT_CASES (
    case_id STRING PRIMARY KEY,
    customer_id STRING NOT NULL,
    product_id STRING,
    alert_id STRING,
    case_number STRING,
    case_title STRING,
    case_description STRING,
    case_priority STRING,
    case_status STRING,
    case_category STRING,
    reported_by STRING,
    assigned_engineer STRING,
    created_date TIMESTAMP_NTZ,
    last_updated TIMESTAMP_NTZ,
    resolved_date TIMESTAMP_NTZ,
    resolution_notes STRING,
    customer_satisfaction_score INTEGER,
    created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);

-- Generate Support Cases from Security Alerts
INSERT INTO SUPPORT_CASES
SELECT 
    'CASE-' || UUID_STRING() AS case_id,
    sa.customer_id,
    sa.product_id,
    sa.alert_id,
    'CS-2024-' || LPAD(ROW_NUMBER() OVER (ORDER BY sa.alert_timestamp), 6, '0') AS case_number,
    sa.alert_title AS case_title,
    sa.alert_description || ' Customer requires assistance with threat remediation and prevention measures.' AS case_description,
    sa.alert_severity AS case_priority,
    CASE UNIFORM(1, 10, RANDOM(SEQ8()))
        WHEN 1, 2 THEN 'New'
        WHEN 3, 4 THEN 'In Progress'
        WHEN 5 THEN 'Pending Customer'
        WHEN 6, 7, 8 THEN 'Resolved'
        ELSE 'Closed'
    END AS case_status,
    CASE UNIFORM(1, 8, RANDOM(SEQ8()))
        WHEN 1 THEN 'Security Incident'
        WHEN 2 THEN 'Configuration Issue'
        WHEN 3 THEN 'Performance Problem'
        WHEN 4 THEN 'Feature Request'
        WHEN 5 THEN 'Technical Question'
        WHEN 6 THEN 'Bug Report'
        WHEN 7 THEN 'Integration Issue'
        ELSE 'Training Request'
    END AS case_category,
    c.customer_name || ' - Security Team' AS reported_by,
    'Engineer-' || UNIFORM(101, 150, RANDOM(SEQ8())) AS assigned_engineer,
    DATEADD(minute, UNIFORM(0, 120, RANDOM(SEQ8())), sa.alert_timestamp) AS created_date,
    DATEADD(hour, UNIFORM(1, 48, RANDOM(SEQ8())), sa.alert_timestamp) AS last_updated,
    CASE 
        WHEN UNIFORM(1, 10, RANDOM(SEQ8())) >= 3 
        THEN DATEADD(hour, UNIFORM(2, 72, RANDOM(SEQ8())), sa.alert_timestamp)
        ELSE NULL
    END AS resolved_date,
    CASE 
        WHEN UNIFORM(1, 10, RANDOM(SEQ8())) >= 3 
        THEN 'Issue resolved. ' || sa.recommended_action || ' Security posture verified and monitoring enhanced.'
        ELSE NULL
    END AS resolution_notes,
    CASE 
        WHEN UNIFORM(1, 10, RANDOM(SEQ8())) >= 3 
        THEN UNIFORM(3, 5, RANDOM(SEQ8()))  -- 3-5 stars
        ELSE NULL
    END AS customer_satisfaction_score,
    CURRENT_TIMESTAMP() AS created_at
FROM SECURITY_ALERTS sa
JOIN CUSTOMERS c ON sa.customer_id = c.customer_id
WHERE sa.alert_severity IN ('Critical', 'High') 
   OR UNIFORM(0, 10, RANDOM(SEQ8())) <= 3;  -- All critical/high alerts + 30% of others

-- Add some additional general support cases not related to alerts
INSERT INTO SUPPORT_CASES
SELECT 
    'CASE-' || UUID_STRING() AS case_id,
    c.customer_id,
    p.product_id,
    NULL AS alert_id,
    'CS-2024-' || LPAD(100000 + ROW_NUMBER() OVER (ORDER BY c.customer_id), 6, '0') AS case_number,
    CASE UNIFORM(1, 10, RANDOM(SEQ8()))
        WHEN 1 THEN 'Product Installation Assistance Required'
        WHEN 2 THEN 'Performance Optimization Request'
        WHEN 3 THEN 'Integration with SIEM Platform'
        WHEN 4 THEN 'License Upgrade Inquiry'
        WHEN 5 THEN 'Custom Policy Configuration'
        WHEN 6 THEN 'API Documentation Request'
        WHEN 7 THEN 'User Training Session'
        WHEN 8 THEN 'Reporting Dashboard Setup'
        WHEN 9 THEN 'Multi-Factor Authentication Setup'
        ELSE 'Security Best Practices Consultation'
    END AS case_title,
    'Customer requesting technical assistance with ' || p.product_name AS case_description,
    CASE UNIFORM(1, 4, RANDOM(SEQ8()))
        WHEN 1 THEN 'Critical'
        WHEN 2 THEN 'High'
        WHEN 3 THEN 'Medium'
        ELSE 'Low'
    END AS case_priority,
    CASE UNIFORM(1, 10, RANDOM(SEQ8()))
        WHEN 1 THEN 'New'
        WHEN 2, 3 THEN 'In Progress'
        WHEN 4 THEN 'Pending Customer'
        WHEN 5, 6, 7, 8 THEN 'Resolved'
        ELSE 'Closed'
    END AS case_status,
    CASE UNIFORM(1, 8, RANDOM(SEQ8()))
        WHEN 1 THEN 'Configuration Issue'
        WHEN 2 THEN 'Performance Problem'
        WHEN 3 THEN 'Feature Request'
        WHEN 4 THEN 'Technical Question'
        WHEN 5 THEN 'Bug Report'
        WHEN 6 THEN 'Integration Issue'
        WHEN 7 THEN 'Training Request'
        ELSE 'Consulting'
    END AS case_category,
    c.customer_name || ' - IT Operations' AS reported_by,
    'Engineer-' || UNIFORM(101, 150, RANDOM(SEQ8())) AS assigned_engineer,
    DATEADD(day, UNIFORM(-60, 0, RANDOM(SEQ8())), CURRENT_TIMESTAMP()) AS created_date,
    DATEADD(day, UNIFORM(-30, 0, RANDOM(SEQ8())), CURRENT_TIMESTAMP()) AS last_updated,
    CASE 
        WHEN UNIFORM(1, 10, RANDOM(SEQ8())) >= 2 
        THEN DATEADD(day, UNIFORM(-15, 0, RANDOM(SEQ8())), CURRENT_TIMESTAMP())
        ELSE NULL
    END AS resolved_date,
    CASE 
        WHEN UNIFORM(1, 10, RANDOM(SEQ8())) >= 2 
        THEN 'Issue resolved successfully. Customer satisfied with the solution and additional resources provided.'
        ELSE NULL
    END AS resolution_notes,
    CASE 
        WHEN UNIFORM(1, 10, RANDOM(SEQ8())) >= 2 
        THEN UNIFORM(3, 5, RANDOM(SEQ8()))
        ELSE NULL
    END AS customer_satisfaction_score,
    CURRENT_TIMESTAMP() AS created_at
FROM CUSTOMERS c
CROSS JOIN PRODUCTS p
WHERE UNIFORM(0, 10, RANDOM(99999 + ROW_NUMBER() OVER (ORDER BY c.customer_id))) > 7;

-- ================================================================
-- CREATE VIEWS FOR ANALYSIS
-- ================================================================

-- View: Customer Health Dashboard
CREATE OR REPLACE VIEW VW_CUSTOMER_HEALTH AS
SELECT 
    c.customer_id,
    c.customer_name,
    c.tier,
    c.region,
    COUNT(DISTINCT cd.deployment_id) AS total_deployments,
    COUNT(DISTINCT CASE WHEN sa.alert_severity = 'Critical' THEN sa.alert_id END) AS critical_alerts_count,
    COUNT(DISTINCT CASE WHEN sa.alert_severity = 'High' THEN sa.alert_id END) AS high_alerts_count,
    COUNT(DISTINCT sc.case_id) AS total_support_cases,
    COUNT(DISTINCT CASE WHEN sc.case_status IN ('New', 'In Progress') THEN sc.case_id END) AS open_cases,
    AVG(sc.customer_satisfaction_score) AS avg_satisfaction_score,
    COUNT(DISTINCT te.event_id) AS total_telemetry_events
FROM CUSTOMERS c
LEFT JOIN CUSTOMER_DEPLOYMENTS cd ON c.customer_id = cd.customer_id
LEFT JOIN SECURITY_ALERTS sa ON c.customer_id = sa.customer_id
LEFT JOIN SUPPORT_CASES sc ON c.customer_id = sc.customer_id
LEFT JOIN TELEMETRY_EVENTS te ON c.customer_id = te.customer_id
GROUP BY c.customer_id, c.customer_name, c.tier, c.region;

-- View: Product Performance Metrics
CREATE OR REPLACE VIEW VW_PRODUCT_METRICS AS
SELECT 
    p.product_id,
    p.product_name,
    p.product_category,
    COUNT(DISTINCT cd.deployment_id) AS deployment_count,
    COUNT(DISTINCT te.event_id) AS total_events,
    COUNT(DISTINCT CASE WHEN te.threat_detected THEN te.event_id END) AS threats_detected,
    COUNT(DISTINCT sa.alert_id) AS total_alerts,
    COUNT(DISTINCT sc.case_id) AS support_cases
FROM PRODUCTS p
LEFT JOIN CUSTOMER_DEPLOYMENTS cd ON p.product_id = cd.product_id
LEFT JOIN TELEMETRY_EVENTS te ON p.product_id = te.product_id
LEFT JOIN SECURITY_ALERTS sa ON p.product_id = sa.product_id
LEFT JOIN SUPPORT_CASES sc ON p.product_id = sc.product_id
GROUP BY p.product_id, p.product_name, p.product_category;

-- View: Active Threats Summary
CREATE OR REPLACE VIEW VW_ACTIVE_THREATS AS
SELECT 
    sa.alert_id,
    c.customer_name,
    p.product_name,
    sa.alert_timestamp,
    sa.alert_severity,
    sa.threat_category,
    sa.alert_title,
    sa.alert_status,
    sa.assigned_to,
    sc.case_number,
    sc.case_status
FROM SECURITY_ALERTS sa
JOIN CUSTOMERS c ON sa.customer_id = c.customer_id
JOIN PRODUCTS p ON sa.product_id = p.product_id
LEFT JOIN SUPPORT_CASES sc ON sa.alert_id = sc.alert_id
WHERE sa.alert_status IN ('Open', 'In Progress')
ORDER BY sa.alert_timestamp DESC;

-- ================================================================
-- SAMPLE QUERIES
-- ================================================================

-- Query 1: View all customers with their telemetry summary
SELECT * FROM VW_CUSTOMER_HEALTH ORDER BY critical_alerts_count DESC;

-- Query 2: Top threats for Snowflake
SELECT 
    te.threat_name,
    COUNT(*) AS threat_count,
    p.product_name
FROM TELEMETRY_EVENTS te
JOIN PRODUCTS p ON te.product_id = p.product_id
JOIN CUSTOMERS c ON te.customer_id = c.customer_id
WHERE c.customer_name = 'Snowflake' AND te.threat_detected = TRUE
GROUP BY te.threat_name, p.product_name
ORDER BY threat_count DESC;

-- Query 3: Support cases for Microsoft with Critical priority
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

-- Query 4: Recent alerts for Google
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

-- Query 5: Product effectiveness by threat detection
SELECT * FROM VW_PRODUCT_METRICS ORDER BY threats_detected DESC;

-- ================================================================
-- DATA SUMMARY
-- ================================================================
SELECT 'Data Generation Complete!' AS STATUS;
SELECT '=========================' AS SEPARATOR;
SELECT 'Customers: ' || COUNT(*) AS COUNT FROM CUSTOMERS;
SELECT 'Products: ' || COUNT(*) AS COUNT FROM PRODUCTS;
SELECT 'Deployments: ' || COUNT(*) AS COUNT FROM CUSTOMER_DEPLOYMENTS;
SELECT 'Telemetry Events: ' || COUNT(*) AS COUNT FROM TELEMETRY_EVENTS;
SELECT 'Security Alerts: ' || COUNT(*) AS COUNT FROM SECURITY_ALERTS;
SELECT 'Support Cases: ' || COUNT(*) AS COUNT FROM SUPPORT_CASES;


