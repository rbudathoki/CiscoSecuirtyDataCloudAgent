"""
Cisco Security Cloud - Sample Data Generator
============================================
This script generates comprehensive sample data for Cisco Security products including:
- Customer information (Snowflake, Microsoft, Google, etc.)
- Cisco security product catalog
- Customer deployments
- Telemetry events and data
- Security alerts
- Customer support cases

Requirements:
    pip install snowflake-connector-python pandas faker

Usage:
    python generate_cisco_security_data.py
"""

import snowflake.connector
import pandas as pd
from datetime import datetime, timedelta
import random
import uuid
from faker import Faker
import os

# Initialize Faker for realistic data generation
fake = Faker()

# Snowflake connection parameters (update these with your credentials)
SNOWFLAKE_CONFIG = {
    'user': os.getenv('SNOWFLAKE_USER', 'YOUR_USERNAME'),
    'password': os.getenv('SNOWFLAKE_PASSWORD', 'YOUR_PASSWORD'),
    'account': os.getenv('SNOWFLAKE_ACCOUNT', 'YOUR_ACCOUNT'),
    'warehouse': os.getenv('SNOWFLAKE_WAREHOUSE', 'COMPUTE_WH'),
    'database': 'CISCO_SECURITY_CLOUD',
    'schema': 'TELEMETRY'
}


class CiscoSecurityDataGenerator:
    """Generator for Cisco Security Cloud sample data"""
    
    def __init__(self, conn):
        self.conn = conn
        self.cursor = conn.cursor()
        
    def setup_database(self):
        """Create database and schema"""
        print("Setting up database and schema...")
        self.cursor.execute("CREATE DATABASE IF NOT EXISTS CISCO_SECURITY_CLOUD")
        self.cursor.execute("USE DATABASE CISCO_SECURITY_CLOUD")
        self.cursor.execute("CREATE SCHEMA IF NOT EXISTS TELEMETRY")
        self.cursor.execute("USE SCHEMA TELEMETRY")
        
    def create_tables(self):
        """Create all necessary tables"""
        print("Creating tables...")
        
        # Customers table
        self.cursor.execute("""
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
            )
        """)
        
        # Products table
        self.cursor.execute("""
            CREATE OR REPLACE TABLE PRODUCTS (
                product_id STRING PRIMARY KEY,
                product_name STRING NOT NULL,
                product_category STRING,
                product_version STRING,
                description STRING,
                release_date DATE,
                created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
            )
        """)
        
        # Customer Deployments table
        self.cursor.execute("""
            CREATE OR REPLACE TABLE CUSTOMER_DEPLOYMENTS (
                deployment_id STRING PRIMARY KEY,
                customer_id STRING NOT NULL,
                product_id STRING NOT NULL,
                deployment_date DATE,
                deployment_region STRING,
                license_count INTEGER,
                deployment_status STRING,
                created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
            )
        """)
        
        # Telemetry Events table
        self.cursor.execute("""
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
            )
        """)
        
        # Security Alerts table
        self.cursor.execute("""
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
            )
        """)
        
        # Support Cases table
        self.cursor.execute("""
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
            )
        """)
        
    def generate_customers(self):
        """Generate customer data"""
        print("Generating customer data...")
        
        customers = [
            ('CUST-001', 'Snowflake', 'Cloud Data Platform', 'Enterprise', 'North America', 'Platinum', '2023-01-15', '2026-01-14'),
            ('CUST-002', 'Microsoft', 'Technology', 'Enterprise', 'Global', 'Platinum', '2022-06-01', '2025-05-31'),
            ('CUST-003', 'Google', 'Technology', 'Enterprise', 'Global', 'Platinum', '2023-03-20', '2026-03-19'),
            ('CUST-004', 'Amazon', 'E-Commerce & Cloud', 'Enterprise', 'Global', 'Platinum', '2022-09-10', '2025-09-09'),
            ('CUST-005', 'Meta', 'Social Media', 'Enterprise', 'North America', 'Gold', '2023-07-01', '2026-06-30'),
            ('CUST-006', 'Netflix', 'Streaming', 'Large', 'North America', 'Gold', '2023-02-14', '2026-02-13'),
            ('CUST-007', 'Tesla', 'Automotive', 'Large', 'North America', 'Gold', '2023-05-22', '2026-05-21'),
            ('CUST-008', 'Salesforce', 'CRM Software', 'Enterprise', 'North America', 'Platinum', '2022-11-30', '2025-11-29'),
            ('CUST-009', 'Adobe', 'Software', 'Large', 'North America', 'Gold', '2023-04-18', '2026-04-17'),
            ('CUST-010', 'Oracle', 'Database & Cloud', 'Enterprise', 'Global', 'Platinum', '2022-08-25', '2025-08-24'),
        ]
        
        for customer in customers:
            self.cursor.execute("""
                INSERT INTO CUSTOMERS (customer_id, customer_name, industry, company_size, region, tier, contract_start_date, contract_end_date)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, customer)
        
    def generate_products(self):
        """Generate Cisco security product data"""
        print("Generating product data...")
        
        products = [
            ('PROD-001', 'Cisco Secure Firewall', 'Network Security', 'v7.4.1', 'Next-generation firewall with advanced threat protection', '2023-09-15'),
            ('PROD-002', 'Cisco Secure Endpoint', 'Endpoint Security', 'v8.2.3', 'Advanced endpoint detection and response (EDR)', '2023-08-20'),
            ('PROD-003', 'Cisco Secure Email', 'Email Security', 'v15.5.0', 'Cloud-based email security and threat defense', '2023-07-10'),
            ('PROD-004', 'Cisco Umbrella', 'Cloud Security', 'v3.8.2', 'Cloud-delivered security service (CASB, DNS, SWG)', '2023-10-05'),
            ('PROD-005', 'Cisco SecureX', 'Security Platform', 'v2.9.1', 'Unified security platform and orchestration', '2023-06-30'),
            ('PROD-006', 'Cisco Duo Security', 'Identity & Access', 'v4.5.6', 'Multi-factor authentication and zero trust access', '2023-11-12'),
            ('PROD-007', 'Cisco Secure Workload', 'Application Security', 'v3.7.4', 'Application segmentation and workload protection', '2023-05-18'),
            ('PROD-008', 'Cisco Secure Malware Analytics', 'Threat Intelligence', 'v6.2.8', 'Advanced malware analysis and sandboxing', '2023-08-08'),
            ('PROD-009', 'Cisco Secure Network Analytics', 'Network Visibility', 'v7.3.5', 'Network traffic analysis and threat detection', '2023-09-25'),
            ('PROD-010', 'Cisco Secure Web Appliance', 'Web Security', 'v14.5.2', 'Web security gateway and content filtering', '2023-07-22'),
        ]
        
        for product in products:
            self.cursor.execute("""
                INSERT INTO PRODUCTS (product_id, product_name, product_category, product_version, description, release_date)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, product)
    
    def generate_deployments(self):
        """Generate customer deployment data"""
        print("Generating deployment data...")
        
        # Get all customers and products
        self.cursor.execute("SELECT customer_id, company_size, region FROM CUSTOMERS")
        customers = self.cursor.fetchall()
        
        self.cursor.execute("SELECT product_id FROM PRODUCTS")
        products = [row[0] for row in self.cursor.fetchall()]
        
        deployment_count = 0
        for customer_id, company_size, region in customers:
            # Each customer deploys ~70% of products
            for product_id in products:
                if random.random() > 0.3:  # 70% deployment rate
                    deployment_id = f"DEP-{str(deployment_count).zfill(4)}"
                    deployment_date = fake.date_between(start_date='-365d', end_date='today')
                    
                    if company_size == 'Enterprise':
                        license_count = random.randint(500, 5000)
                    elif company_size == 'Large':
                        license_count = random.randint(100, 499)
                    else:
                        license_count = random.randint(50, 99)
                    
                    self.cursor.execute("""
                        INSERT INTO CUSTOMER_DEPLOYMENTS 
                        (deployment_id, customer_id, product_id, deployment_date, deployment_region, license_count, deployment_status)
                        VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """, (deployment_id, customer_id, product_id, deployment_date, region, license_count, 'Active'))
                    
                    deployment_count += 1
    
    def generate_telemetry_events(self, num_events=10000):
        """Generate telemetry event data"""
        print(f"Generating {num_events} telemetry events...")
        
        # Get all active deployments
        self.cursor.execute("""
            SELECT deployment_id, customer_id, product_id 
            FROM CUSTOMER_DEPLOYMENTS 
            WHERE deployment_status = 'Active'
        """)
        deployments = self.cursor.fetchall()
        
        event_types = ['Connection Attempt', 'File Transfer', 'Authentication', 'DNS Query', 
                      'HTTP Request', 'Email Scan', 'Malware Scan', 'Firewall Block', 
                      'VPN Connection', 'Policy Violation']
        
        event_categories = ['Network Traffic', 'Endpoint Activity', 'Email Activity', 
                           'Web Activity', 'Authentication Activity']
        
        severities = ['Critical', 'High', 'Medium', 'Low']
        protocols = ['TCP', 'UDP', 'ICMP', 'HTTP', 'HTTPS']
        
        threat_names = ['Trojan.GenericKD', 'Ransomware.Lockbit', 'Malware.Agent', 
                       'Phishing.Email', 'Backdoor.RemoteAccess', 'Cryptominer.Bitcoin',
                       'Spyware.Keylogger', 'Botnet.C2Communication']
        
        actions = ['Blocked', 'Quarantined', 'Allowed', 'Alerted', 'Logged']
        locations = ['US-West', 'US-East', 'EU-West', 'EU-Central', 'Asia-Pacific', 
                    'Asia-Southeast', 'South America', 'Middle East']
        
        batch_size = 1000
        for i in range(0, num_events, batch_size):
            batch = []
            for _ in range(min(batch_size, num_events - i)):
                deployment = random.choice(deployments)
                event_id = f"EVT-{str(uuid.uuid4())}"
                event_timestamp = fake.date_time_between(start_date='-90d', end_date='now')
                threat_detected = random.random() < 0.2  # 20% threat detection rate
                
                event_data = (
                    event_id,
                    deployment[0],  # deployment_id
                    deployment[1],  # customer_id
                    deployment[2],  # product_id
                    event_timestamp,
                    random.choice(event_types),
                    random.choice(event_categories),
                    random.choice(severities),
                    fake.ipv4_private(),
                    fake.ipv4_public(),
                    random.choice(protocols),
                    random.choice([80, 443, 22, 3389, 25, 53, random.randint(1024, 65535)]),
                    random.randint(100, 1000000),
                    random.randint(100, 1000000),
                    random.randint(1, 1000),
                    random.randint(1, 1000),
                    threat_detected,
                    random.choice(threat_names) if threat_detected else None,
                    random.choice(actions),
                    f"user_{random.randint(1000, 9999)}",
                    f"device_{str(uuid.uuid4())}",
                    random.choice(locations)
                )
                batch.append(event_data)
            
            self.cursor.executemany("""
                INSERT INTO TELEMETRY_EVENTS 
                (event_id, deployment_id, customer_id, product_id, event_timestamp, event_type, 
                 event_category, severity, source_ip, destination_ip, protocol, port, bytes_sent, 
                 bytes_received, packets_sent, packets_received, threat_detected, threat_name, 
                 action_taken, user_id, device_id, geo_location)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, batch)
            
            print(f"  Inserted {min(i + batch_size, num_events)}/{num_events} events")
    
    def generate_security_alerts(self):
        """Generate security alerts from telemetry events with threats"""
        print("Generating security alerts...")
        
        # Get all events with threats detected
        self.cursor.execute("""
            SELECT event_id, customer_id, product_id, event_timestamp, severity, 
                   threat_name, source_ip, destination_ip, port, action_taken, 
                   device_id, user_id
            FROM TELEMETRY_EVENTS 
            WHERE threat_detected = TRUE
        """)
        threat_events = self.cursor.fetchall()
        
        alert_types = ['Malware Detection', 'Intrusion Attempt', 'Data Exfiltration', 
                      'Suspicious Activity', 'Policy Violation', 'Anomaly Detection']
        
        teams = ['SOC-Team-Alpha', 'SOC-Team-Beta', 'SOC-Team-Gamma', 
                'Security-Engineering', 'Incident-Response']
        
        alert_statuses = ['Open', 'In Progress', 'Resolved', 'False Positive', 'Closed']
        
        for event in threat_events:
            alert_id = f"ALERT-{str(uuid.uuid4())}"
            event_id, customer_id, product_id, event_timestamp, severity = event[:5]
            threat_name, source_ip, destination_ip, port, action_taken = event[5:10]
            device_id, user_id = event[10:]
            
            # Determine threat category
            if 'Ransomware' in threat_name:
                threat_category = 'Ransomware'
            elif 'Trojan' in threat_name:
                threat_category = 'Trojan'
            elif 'Phishing' in threat_name:
                threat_category = 'Phishing'
            elif 'Malware' in threat_name:
                threat_category = 'Malware'
            elif 'Backdoor' in threat_name:
                threat_category = 'Backdoor'
            elif 'Cryptominer' in threat_name:
                threat_category = 'Cryptominer'
            elif 'Spyware' in threat_name:
                threat_category = 'Spyware'
            else:
                threat_category = 'Advanced Threat'
            
            alert_title = f"Security Threat: {threat_name} detected on {source_ip}"
            alert_description = f"Threat detected from source IP {source_ip} attempting to connect to {destination_ip} on port {port}. Action taken: {action_taken}"
            
            # Recommended action based on severity
            if severity == 'Critical':
                recommended_action = 'Immediate isolation required. Escalate to security team.'
            elif severity == 'High':
                recommended_action = 'Investigate and contain within 1 hour.'
            elif severity == 'Medium':
                recommended_action = 'Review and apply security patches.'
            else:
                recommended_action = 'Monitor and log for future analysis.'
            
            alert_status = random.choice(alert_statuses)
            resolution_time = random.randint(15, 480) if alert_status in ['Resolved', 'Closed'] else None
            
            self.cursor.execute("""
                INSERT INTO SECURITY_ALERTS 
                (alert_id, event_id, customer_id, product_id, alert_timestamp, alert_type, 
                 alert_severity, alert_title, alert_description, threat_category, affected_assets, 
                 recommended_action, alert_status, assigned_to, resolution_time_minutes)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (alert_id, event_id, customer_id, product_id, event_timestamp, 
                  random.choice(alert_types), severity, alert_title, alert_description, 
                  threat_category, f"{device_id}, {user_id}", recommended_action, 
                  alert_status, random.choice(teams), resolution_time))
    
    def generate_support_cases(self):
        """Generate customer support cases"""
        print("Generating support cases...")
        
        # Get customers
        self.cursor.execute("SELECT customer_id, customer_name FROM CUSTOMERS")
        customers = {row[0]: row[1] for row in self.cursor.fetchall()}
        
        # Get products
        self.cursor.execute("SELECT product_id, product_name FROM PRODUCTS")
        products = {row[0]: row[1] for row in self.cursor.fetchall()}
        
        # Generate cases from critical/high severity alerts
        self.cursor.execute("""
            SELECT alert_id, customer_id, product_id, alert_timestamp, alert_severity, 
                   alert_title, alert_description, recommended_action
            FROM SECURITY_ALERTS 
            WHERE alert_severity IN ('Critical', 'High')
        """)
        alerts = self.cursor.fetchall()
        
        case_number = 1
        case_statuses = ['New', 'In Progress', 'Pending Customer', 'Resolved', 'Closed']
        case_categories = ['Security Incident', 'Configuration Issue', 'Performance Problem', 
                          'Feature Request', 'Technical Question', 'Bug Report', 
                          'Integration Issue', 'Training Request']
        
        for alert in alerts:
            case_id = f"CASE-{str(uuid.uuid4())}"
            alert_id, customer_id, product_id = alert[:3]
            alert_timestamp, severity, alert_title, alert_description, recommended_action = alert[3:]
            
            case_status = random.choice(case_statuses)
            created_date = alert_timestamp + timedelta(minutes=random.randint(0, 120))
            last_updated = created_date + timedelta(hours=random.randint(1, 48))
            
            resolved_date = None
            resolution_notes = None
            satisfaction_score = None
            
            if case_status in ['Resolved', 'Closed']:
                resolved_date = created_date + timedelta(hours=random.randint(2, 72))
                resolution_notes = f"Issue resolved. {recommended_action} Security posture verified and monitoring enhanced."
                satisfaction_score = random.randint(3, 5)
            
            self.cursor.execute("""
                INSERT INTO SUPPORT_CASES 
                (case_id, customer_id, product_id, alert_id, case_number, case_title, 
                 case_description, case_priority, case_status, case_category, reported_by, 
                 assigned_engineer, created_date, last_updated, resolved_date, resolution_notes, 
                 customer_satisfaction_score)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (case_id, customer_id, product_id, alert_id, f"CS-2024-{str(case_number).zfill(6)}", 
                  alert_title, alert_description + " Customer requires assistance with threat remediation.",
                  severity, case_status, random.choice(case_categories), 
                  f"{customers[customer_id]} - Security Team", 
                  f"Engineer-{random.randint(101, 150)}", created_date, last_updated, 
                  resolved_date, resolution_notes, satisfaction_score))
            
            case_number += 1
        
        # Generate additional general support cases
        print("Generating general support cases...")
        case_titles = [
            'Product Installation Assistance Required',
            'Performance Optimization Request',
            'Integration with SIEM Platform',
            'License Upgrade Inquiry',
            'Custom Policy Configuration',
            'API Documentation Request',
            'User Training Session',
            'Reporting Dashboard Setup',
            'Multi-Factor Authentication Setup',
            'Security Best Practices Consultation'
        ]
        
        priorities = ['Critical', 'High', 'Medium', 'Low']
        
        for customer_id, customer_name in customers.items():
            # Each customer gets 2-5 general cases
            for _ in range(random.randint(2, 5)):
                case_id = f"CASE-{str(uuid.uuid4())}"
                product_id = random.choice(list(products.keys()))
                
                case_status = random.choice(case_statuses)
                priority = random.choice(priorities)
                created_date = fake.date_time_between(start_date='-60d', end_date='now')
                last_updated = created_date + timedelta(days=random.randint(1, 30))
                
                resolved_date = None
                resolution_notes = None
                satisfaction_score = None
                
                if case_status in ['Resolved', 'Closed']:
                    resolved_date = created_date + timedelta(days=random.randint(1, 15))
                    resolution_notes = "Issue resolved successfully. Customer satisfied with the solution."
                    satisfaction_score = random.randint(3, 5)
                
                self.cursor.execute("""
                    INSERT INTO SUPPORT_CASES 
                    (case_id, customer_id, product_id, alert_id, case_number, case_title, 
                     case_description, case_priority, case_status, case_category, reported_by, 
                     assigned_engineer, created_date, last_updated, resolved_date, resolution_notes, 
                     customer_satisfaction_score)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (case_id, customer_id, product_id, None, f"CS-2024-{str(case_number).zfill(6)}", 
                      random.choice(case_titles), 
                      f"Customer requesting technical assistance with {products[product_id]}",
                      priority, case_status, random.choice(case_categories), 
                      f"{customer_name} - IT Operations", 
                      f"Engineer-{random.randint(101, 150)}", created_date, last_updated, 
                      resolved_date, resolution_notes, satisfaction_score))
                
                case_number += 1
    
    def create_views(self):
        """Create analytical views"""
        print("Creating analytical views...")
        
        # Customer Health Dashboard
        self.cursor.execute("""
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
            GROUP BY c.customer_id, c.customer_name, c.tier, c.region
        """)
        
        # Product Performance Metrics
        self.cursor.execute("""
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
            GROUP BY p.product_id, p.product_name, p.product_category
        """)
        
        # Active Threats Summary
        self.cursor.execute("""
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
            ORDER BY sa.alert_timestamp DESC
        """)
    
    def print_summary(self):
        """Print summary of generated data"""
        print("\n" + "="*60)
        print("DATA GENERATION COMPLETE!")
        print("="*60)
        
        tables = [
            'CUSTOMERS', 'PRODUCTS', 'CUSTOMER_DEPLOYMENTS', 
            'TELEMETRY_EVENTS', 'SECURITY_ALERTS', 'SUPPORT_CASES'
        ]
        
        for table in tables:
            self.cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = self.cursor.fetchone()[0]
            print(f"{table}: {count:,} records")
        
        print("="*60)
        print("\nSample Queries:")
        print("1. SELECT * FROM VW_CUSTOMER_HEALTH;")
        print("2. SELECT * FROM VW_PRODUCT_METRICS;")
        print("3. SELECT * FROM VW_ACTIVE_THREATS;")
        print("="*60)


def main():
    """Main execution function"""
    print("Cisco Security Cloud - Data Generator")
    print("="*60)
    
    try:
        # Connect to Snowflake
        print("Connecting to Snowflake...")
        conn = snowflake.connector.connect(**SNOWFLAKE_CONFIG)
        
        # Initialize generator
        generator = CiscoSecurityDataGenerator(conn)
        
        # Execute generation steps
        generator.setup_database()
        generator.create_tables()
        generator.generate_customers()
        generator.generate_products()
        generator.generate_deployments()
        generator.generate_telemetry_events(num_events=10000)
        generator.generate_security_alerts()
        generator.generate_support_cases()
        generator.create_views()
        
        # Commit all changes
        conn.commit()
        
        # Print summary
        generator.print_summary()
        
    except Exception as e:
        print(f"Error: {str(e)}")
        raise
    finally:
        if conn:
            conn.close()
            print("\nConnection closed.")


if __name__ == "__main__":
    main()


