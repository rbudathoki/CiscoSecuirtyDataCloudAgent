"""
Cisco Security Cloud - Customer Data Query Script
=================================================
This script provides example queries to analyze customer telemetry data
for specific customers like Snowflake, Microsoft, and Google.

Usage:
    python query_customer_data.py --customer "Snowflake"
    python query_customer_data.py --all
"""

import snowflake.connector
import pandas as pd
import os
import argparse
from datetime import datetime

# Snowflake connection parameters
SNOWFLAKE_CONFIG = {
    'user': os.getenv('SNOWFLAKE_USER', 'YOUR_USERNAME'),
    'password': os.getenv('SNOWFLAKE_PASSWORD', 'YOUR_PASSWORD'),
    'account': os.getenv('SNOWFLAKE_ACCOUNT', 'YOUR_ACCOUNT'),
    'warehouse': os.getenv('SNOWFLAKE_WAREHOUSE', 'COMPUTE_WH'),
    'database': 'CISCO_SECURITY_CLOUD',
    'schema': 'TELEMETRY'
}


class CiscoSecurityAnalyzer:
    """Analyzer for Cisco Security Cloud customer data"""
    
    def __init__(self):
        self.conn = None
        self.cursor = None
        
    def connect(self):
        """Connect to Snowflake"""
        print("Connecting to Snowflake...")
        self.conn = snowflake.connector.connect(**SNOWFLAKE_CONFIG)
        self.cursor = self.conn.cursor()
        print("✓ Connected successfully\n")
    
    def disconnect(self):
        """Disconnect from Snowflake"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
        print("\n✓ Connection closed")
    
    def get_customer_overview(self, customer_name):
        """Get comprehensive overview for a specific customer"""
        print(f"\n{'='*80}")
        print(f"CUSTOMER OVERVIEW: {customer_name}")
        print(f"{'='*80}\n")
        
        query = """
        SELECT 
            c.customer_name,
            c.industry,
            c.tier,
            c.region,
            c.company_size,
            c.contract_start_date,
            c.contract_end_date,
            DATEDIFF(day, CURRENT_DATE, c.contract_end_date) AS days_until_renewal
        FROM CUSTOMERS c
        WHERE c.customer_name = %s
        """
        
        self.cursor.execute(query, (customer_name,))
        result = self.cursor.fetchone()
        
        if result:
            print(f"Customer Name:       {result[0]}")
            print(f"Industry:            {result[1]}")
            print(f"Tier:                {result[2]}")
            print(f"Region:              {result[3]}")
            print(f"Company Size:        {result[4]}")
            print(f"Contract Start:      {result[5]}")
            print(f"Contract End:        {result[6]}")
            print(f"Days Until Renewal:  {result[7]} days")
        else:
            print(f"Customer '{customer_name}' not found.")
            return False
        
        return True
    
    def get_deployment_summary(self, customer_name):
        """Get product deployment summary"""
        print(f"\n{'-'*80}")
        print(f"PRODUCT DEPLOYMENTS")
        print(f"{'-'*80}\n")
        
        query = """
        SELECT 
            p.product_name,
            p.product_category,
            p.product_version,
            cd.deployment_date,
            cd.license_count,
            cd.deployment_status
        FROM CUSTOMER_DEPLOYMENTS cd
        JOIN CUSTOMERS c ON cd.customer_id = c.customer_id
        JOIN PRODUCTS p ON cd.product_id = p.product_id
        WHERE c.customer_name = %s
        ORDER BY cd.deployment_date DESC
        """
        
        df = pd.read_sql(query, self.conn, params=(customer_name,))
        
        if not df.empty:
            print(df.to_string(index=False))
            print(f"\nTotal Deployments: {len(df)}")
            print(f"Total Licenses: {df['LICENSE_COUNT'].sum():,}")
        else:
            print("No deployments found.")
    
    def get_threat_summary(self, customer_name):
        """Get threat and alert summary"""
        print(f"\n{'-'*80}")
        print(f"SECURITY THREATS & ALERTS")
        print(f"{'-'*80}\n")
        
        # Overall threat statistics
        query = """
        SELECT 
            COUNT(DISTINCT te.event_id) AS total_events,
            COUNT(DISTINCT CASE WHEN te.threat_detected THEN te.event_id END) AS threats_detected,
            COUNT(DISTINCT sa.alert_id) AS total_alerts,
            COUNT(DISTINCT CASE WHEN sa.alert_severity = 'Critical' THEN sa.alert_id END) AS critical_alerts,
            COUNT(DISTINCT CASE WHEN sa.alert_severity = 'High' THEN sa.alert_id END) AS high_alerts,
            COUNT(DISTINCT CASE WHEN sa.alert_status IN ('Open', 'In Progress') THEN sa.alert_id END) AS open_alerts
        FROM CUSTOMERS c
        LEFT JOIN TELEMETRY_EVENTS te ON c.customer_id = te.customer_id
        LEFT JOIN SECURITY_ALERTS sa ON c.customer_id = sa.customer_id
        WHERE c.customer_name = %s
        """
        
        self.cursor.execute(query, (customer_name,))
        result = self.cursor.fetchone()
        
        print(f"Total Telemetry Events:  {result[0]:,}")
        print(f"Threats Detected:        {result[1]:,}")
        print(f"Security Alerts:         {result[2]:,}")
        print(f"  - Critical:            {result[3]:,}")
        print(f"  - High:                {result[4]:,}")
        print(f"  - Open/In Progress:    {result[5]:,}")
        
        # Top threats by type
        print(f"\nTop Threat Types:")
        query = """
        SELECT 
            te.threat_name,
            COUNT(*) AS threat_count,
            COUNT(DISTINCT te.source_ip) AS unique_sources
        FROM TELEMETRY_EVENTS te
        JOIN CUSTOMERS c ON te.customer_id = c.customer_id
        WHERE c.customer_name = %s 
          AND te.threat_detected = TRUE
        GROUP BY te.threat_name
        ORDER BY threat_count DESC
        LIMIT 5
        """
        
        df = pd.read_sql(query, self.conn, params=(customer_name,))
        if not df.empty:
            print(df.to_string(index=False))
    
    def get_recent_alerts(self, customer_name, limit=10):
        """Get recent security alerts"""
        print(f"\n{'-'*80}")
        print(f"RECENT SECURITY ALERTS (Last {limit})")
        print(f"{'-'*80}\n")
        
        query = """
        SELECT 
            sa.alert_timestamp,
            sa.alert_severity,
            sa.threat_category,
            sa.alert_title,
            sa.alert_status,
            sa.assigned_to,
            p.product_name
        FROM SECURITY_ALERTS sa
        JOIN CUSTOMERS c ON sa.customer_id = c.customer_id
        JOIN PRODUCTS p ON sa.product_id = p.product_id
        WHERE c.customer_name = %s
        ORDER BY sa.alert_timestamp DESC
        LIMIT %s
        """
        
        df = pd.read_sql(query, self.conn, params=(customer_name, limit))
        
        if not df.empty:
            print(df.to_string(index=False))
        else:
            print("No alerts found.")
    
    def get_support_case_summary(self, customer_name):
        """Get support case summary"""
        print(f"\n{'-'*80}")
        print(f"SUPPORT CASES")
        print(f"{'-'*80}\n")
        
        # Overall case statistics
        query = """
        SELECT 
            COUNT(*) AS total_cases,
            COUNT(CASE WHEN case_priority = 'Critical' THEN 1 END) AS critical_cases,
            COUNT(CASE WHEN case_priority = 'High' THEN 1 END) AS high_cases,
            COUNT(CASE WHEN case_status IN ('New', 'In Progress') THEN 1 END) AS open_cases,
            COUNT(CASE WHEN case_status IN ('Resolved', 'Closed') THEN 1 END) AS closed_cases,
            AVG(customer_satisfaction_score) AS avg_satisfaction,
            AVG(DATEDIFF(hour, created_date, resolved_date)) AS avg_resolution_hours
        FROM SUPPORT_CASES sc
        JOIN CUSTOMERS c ON sc.customer_id = c.customer_id
        WHERE c.customer_name = %s
        """
        
        self.cursor.execute(query, (customer_name,))
        result = self.cursor.fetchone()
        
        print(f"Total Cases:             {result[0]:,}")
        print(f"  - Critical:            {result[1]:,}")
        print(f"  - High:                {result[2]:,}")
        print(f"  - Open/In Progress:    {result[3]:,}")
        print(f"  - Resolved/Closed:     {result[4]:,}")
        print(f"Avg Satisfaction Score:  {result[5]:.2f}/5.0" if result[5] else "N/A")
        print(f"Avg Resolution Time:     {result[6]:.1f} hours" if result[6] else "N/A")
        
        # Recent critical cases
        print(f"\nRecent Critical/High Priority Cases:")
        query = """
        SELECT 
            sc.case_number,
            sc.case_priority,
            sc.case_status,
            sc.case_title,
            sc.created_date,
            p.product_name
        FROM SUPPORT_CASES sc
        JOIN CUSTOMERS c ON sc.customer_id = c.customer_id
        JOIN PRODUCTS p ON sc.product_id = p.product_id
        WHERE c.customer_name = %s
          AND sc.case_priority IN ('Critical', 'High')
        ORDER BY sc.created_date DESC
        LIMIT 10
        """
        
        df = pd.read_sql(query, self.conn, params=(customer_name,))
        if not df.empty:
            print(df.to_string(index=False))
        else:
            print("No critical/high priority cases found.")
    
    def get_product_effectiveness(self, customer_name):
        """Analyze product effectiveness for customer"""
        print(f"\n{'-'*80}")
        print(f"PRODUCT EFFECTIVENESS ANALYSIS")
        print(f"{'-'*80}\n")
        
        query = """
        SELECT 
            p.product_name,
            p.product_category,
            COUNT(DISTINCT te.event_id) AS total_events,
            COUNT(DISTINCT CASE WHEN te.threat_detected THEN te.event_id END) AS threats_detected,
            COUNT(DISTINCT sa.alert_id) AS alerts_generated,
            COUNT(DISTINCT sc.case_id) AS support_cases
        FROM PRODUCTS p
        JOIN CUSTOMER_DEPLOYMENTS cd ON p.product_id = cd.product_id
        JOIN CUSTOMERS c ON cd.customer_id = c.customer_id
        LEFT JOIN TELEMETRY_EVENTS te ON p.product_id = te.product_id AND c.customer_id = te.customer_id
        LEFT JOIN SECURITY_ALERTS sa ON p.product_id = sa.product_id AND c.customer_id = sa.customer_id
        LEFT JOIN SUPPORT_CASES sc ON p.product_id = sc.product_id AND c.customer_id = sc.customer_id
        WHERE c.customer_name = %s
        GROUP BY p.product_name, p.product_category
        ORDER BY threats_detected DESC
        """
        
        df = pd.read_sql(query, self.conn, params=(customer_name,))
        
        if not df.empty:
            print(df.to_string(index=False))
        else:
            print("No product data found.")
    
    def analyze_customer(self, customer_name):
        """Run complete analysis for a customer"""
        if not self.get_customer_overview(customer_name):
            return
        
        self.get_deployment_summary(customer_name)
        self.get_threat_summary(customer_name)
        self.get_recent_alerts(customer_name, limit=10)
        self.get_support_case_summary(customer_name)
        self.get_product_effectiveness(customer_name)
        
        print(f"\n{'='*80}\n")
    
    def analyze_all_customers(self):
        """Analyze all customers in the database"""
        print("\n" + "="*80)
        print("ALL CUSTOMERS HEALTH DASHBOARD")
        print("="*80 + "\n")
        
        query = """
        SELECT * FROM VW_CUSTOMER_HEALTH 
        ORDER BY critical_alerts_count DESC
        """
        
        df = pd.read_sql(query, self.conn)
        
        if not df.empty:
            print(df.to_string(index=False))
            print(f"\nTotal Customers: {len(df)}")
        else:
            print("No customer data found.")


def main():
    """Main execution function"""
    parser = argparse.ArgumentParser(
        description='Query and analyze Cisco Security Cloud customer data'
    )
    parser.add_argument(
        '--customer',
        type=str,
        help='Customer name to analyze (e.g., "Snowflake", "Microsoft", "Google")'
    )
    parser.add_argument(
        '--all',
        action='store_true',
        help='Show summary for all customers'
    )
    
    args = parser.parse_args()
    
    analyzer = CiscoSecurityAnalyzer()
    
    try:
        analyzer.connect()
        
        if args.all:
            analyzer.analyze_all_customers()
        elif args.customer:
            analyzer.analyze_customer(args.customer)
        else:
            # Default: Show all customers overview
            print("\nNo specific customer specified. Showing all customers overview.")
            print("Use --customer 'CustomerName' for detailed analysis.")
            print("Use --all for summary of all customers.\n")
            analyzer.analyze_all_customers()
            
            # Show available customers
            print("\n" + "-"*80)
            print("Available customers for detailed analysis:")
            print("-"*80)
            analyzer.cursor.execute("SELECT customer_name FROM CUSTOMERS ORDER BY customer_name")
            customers = [row[0] for row in analyzer.cursor.fetchall()]
            for customer in customers:
                print(f"  - {customer}")
            print("\nExample: python query_customer_data.py --customer 'Snowflake'")
    
    except Exception as e:
        print(f"\nError: {str(e)}")
        raise
    finally:
        analyzer.disconnect()


if __name__ == "__main__":
    main()


