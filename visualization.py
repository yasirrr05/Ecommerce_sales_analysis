"""
E-Commerce Sales Visualization Script
Author: [Your Name]
Date: March 10, 2026

This script connects to PostgreSQL database, runs SQL queries,
and generates 5 business intelligence visualizations.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import psycopg2
from datetime import datetime

# Set visualization style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

# Database connection parameters
DB_CONFIG = {
    'host': 'localhost',
    'database': 'ecommerce_db',
    'user': 'postgres',
    'password': 'root',  # Change this to YOUR password!
    'port': 5432
}

def connect_to_db():
    """Establish connection to PostgreSQL database"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        print("✅ Database connection successful!")
        return conn
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return None

def execute_query(conn, query):
    """Execute SQL query and return results as DataFrame"""
    try:
        df = pd.read_sql_query(query, conn)
        print(f"✅ Query executed: {len(df)} rows returned")
        return df
    except Exception as e:
        print(f"❌ Query failed: {e}")
        return None

# ============================================
# CHART 1: REVENUE BY COUNTRY (Bar Chart)
# ============================================
def create_revenue_by_country_chart(conn):
    """Bar chart showing revenue contribution by country"""
    
    query = """
    SELECT 
        country,
        ROUND(SUM(quantity * unit_price)::NUMERIC, 2) as revenue,
        COUNT(DISTINCT customer_id) as customers
    FROM sales
    WHERE quantity > 0 AND unit_price > 0
    GROUP BY country
    ORDER BY revenue DESC;
    """
    
    df = execute_query(conn, query)
    
    if df is None:
        return
    
    # Create figure
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Create bar chart
    bars = ax.bar(df['country'], df['revenue'], color='steelblue', alpha=0.8)
    
    # Highlight top country
    bars[0].set_color('darkgreen')
    bars[0].set_alpha(1.0)
    
    # Add value labels on bars
    for i, (country, revenue) in enumerate(zip(df['country'], df['revenue'])):
        ax.text(i, revenue + 50, f'${revenue:,.0f}', 
                ha='center', va='bottom', fontweight='bold')
    
    # Formatting
    ax.set_xlabel('Country', fontsize=12, fontweight='bold')
    ax.set_ylabel('Revenue ($)', fontsize=12, fontweight='bold')
    ax.set_title('Revenue by Country - Geographic Concentration Analysis', 
                 fontsize=14, fontweight='bold', pad=20)
    
    # Add subtitle showing concentration
    uk_pct = (df['revenue'].iloc[0] / df['revenue'].sum() * 100)
    ax.text(0.5, 0.95, f'UK represents {uk_pct:.1f}% of total revenue',
            transform=ax.transAxes, ha='center', 
            style='italic', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    # Rotate x-axis labels
    plt.xticks(rotation=45, ha='right')
    
    # Add grid
    ax.yaxis.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('charts/revenue_by_country.png', dpi=300, bbox_inches='tight')
    print("✅ Chart saved: revenue_by_country.png")
    plt.close()

# ============================================
# CHART 2: CUSTOMER SEGMENTS (Pie Chart)
# ============================================
def create_customer_segments_chart(conn):
    """Pie chart showing customer value distribution"""
    
    query = """
    WITH customer_value AS (
        SELECT 
            customer_id,
            SUM(quantity * unit_price) as total_spent
        FROM sales
        WHERE quantity > 0 AND unit_price > 0
        GROUP BY customer_id
    )
    SELECT 
        CASE 
            WHEN total_spent > 200 THEN 'VIP (>$200)'
            WHEN total_spent > 100 THEN 'High ($100-200)'
            WHEN total_spent > 50 THEN 'Medium ($50-100)'
            ELSE 'Low (<$50)'
        END as segment,
        COUNT(*) as num_customers,
        ROUND(SUM(total_spent)::NUMERIC, 2) as segment_revenue
    FROM customer_value
    GROUP BY segment
    ORDER BY segment_revenue DESC;
    """
    
    df = execute_query(conn, query)
    
    if df is None:
        return
    
    # Create figure
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Pie chart 1: By customer count
    colors = ['#2ecc71', '#3498db', '#f39c12', '#e74c3c']
    explode = (0.1, 0, 0, 0)  # Explode VIP segment
    
    ax1.pie(df['num_customers'], labels=df['segment'], autopct='%1.1f%%',
            colors=colors, explode=explode, startangle=90, shadow=True)
    ax1.set_title('Customer Distribution by Segment', fontsize=12, fontweight='bold')
    
    # Pie chart 2: By revenue
    ax2.pie(df['segment_revenue'], labels=df['segment'], autopct='%1.1f%%',
            colors=colors, explode=explode, startangle=90, shadow=True)
    ax2.set_title('Revenue Distribution by Segment', fontsize=12, fontweight='bold')
    
    # Main title
    fig.suptitle('Customer Segmentation Analysis - Count vs Revenue', 
                 fontsize=14, fontweight='bold', y=1.02)
    
    plt.tight_layout()
    plt.savefig('charts/customer_segments.png', dpi=300, bbox_inches='tight')
    print("✅ Chart saved: customer_segments.png")
    plt.close()

# ============================================
# CHART 3: DAILY SALES TREND (Line Chart)
# ============================================
def create_daily_sales_trend_chart(conn):
    """Line chart showing sales trend over time"""
    
    query = """
    SELECT 
        DATE(invoice_date) as sale_date,
        COUNT(DISTINCT invoice_no) as orders,
        ROUND(SUM(quantity * unit_price)::NUMERIC, 2) as revenue
    FROM sales
    WHERE quantity > 0 AND unit_price > 0
    GROUP BY DATE(invoice_date)
    ORDER BY sale_date;
    """
    
    df = execute_query(conn, query)
    
    if df is None:
        return
    
    # Convert date to datetime
    df['sale_date'] = pd.to_datetime(df['sale_date'])
    
    # Create figure with dual y-axis
    fig, ax1 = plt.subplots(figsize=(14, 6))
    
    # Revenue line (primary y-axis)
    color = 'steelblue'
    ax1.set_xlabel('Date', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Revenue ($)', color=color, fontsize=12, fontweight='bold')
    line1 = ax1.plot(df['sale_date'], df['revenue'], color=color, 
                     linewidth=2.5, marker='o', markersize=6, label='Revenue')
    ax1.tick_params(axis='y', labelcolor=color)
    ax1.fill_between(df['sale_date'], df['revenue'], alpha=0.3, color=color)
    
    # Orders line (secondary y-axis)
    ax2 = ax1.twinx()
    color = 'darkorange'
    ax2.set_ylabel('Number of Orders', color=color, fontsize=12, fontweight='bold')
    line2 = ax2.plot(df['sale_date'], df['orders'], color=color, 
                     linewidth=2, marker='s', markersize=5, linestyle='--', label='Orders')
    ax2.tick_params(axis='y', labelcolor=color)
    
    # Title
    ax1.set_title('Daily Sales Performance - Revenue & Order Volume Trend', 
                  fontsize=14, fontweight='bold', pad=20)
    
    # Add average lines
    avg_revenue = df['revenue'].mean()
    ax1.axhline(y=avg_revenue, color='steelblue', linestyle=':', 
                alpha=0.5, label=f'Avg Revenue: ${avg_revenue:.0f}')
    
    # Grid
    ax1.grid(True, alpha=0.3)
    
    # Legend
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    # Format x-axis dates
    plt.xticks(rotation=45, ha='right')
    
    plt.tight_layout()
    plt.savefig('charts/daily_sales_trend.png', dpi=300, bbox_inches='tight')
    print("✅ Chart saved: daily_sales_trend.png")
    plt.close()

# ============================================
# CHART 4: TOP PRODUCTS (Horizontal Bar)
# ============================================
def create_top_products_chart(conn):
    """Horizontal bar chart of top 10 products"""
    
    query = """
    SELECT 
        description,
        SUM(quantity) as units_sold,
        ROUND(SUM(quantity * unit_price)::NUMERIC, 2) as revenue
    FROM sales
    WHERE quantity > 0 AND unit_price > 0
    GROUP BY description
    ORDER BY revenue DESC
    LIMIT 10;
    """
    
    df = execute_query(conn, query)
    
    if df is None:
        return
    
    # Truncate long product names
    df['product_short'] = df['description'].apply(
        lambda x: x[:40] + '...' if len(x) > 40 else x
    )
    
    # Create figure
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Create horizontal bar chart
    bars = ax.barh(df['product_short'], df['revenue'], color='coral', alpha=0.8)
    
    # Highlight top 3
    bars[0].set_color('darkred')
    bars[1].set_color('orangered')
    bars[2].set_color('darkorange')
    
    # Add value labels
    for i, (product, revenue) in enumerate(zip(df['product_short'], df['revenue'])):
        ax.text(revenue + 5, i, f'${revenue:.0f}', 
                va='center', fontweight='bold')
    
    # Formatting
    ax.set_xlabel('Revenue ($)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Product', fontsize=12, fontweight='bold')
    ax.set_title('Top 10 Products by Revenue - Best Sellers Analysis', 
                 fontsize=14, fontweight='bold', pad=20)
    
    # Add subtitle
    total_revenue = df['revenue'].sum()
    ax.text(0.95, 0.05, f'Top 10 Products: ${total_revenue:,.0f} revenue',
            transform=ax.transAxes, ha='right', 
            bbox=dict(boxstyle='round', facecolor='lightyellow'))
    
    # Grid
    ax.xaxis.grid(True, alpha=0.3)
    
    # Invert y-axis so #1 is on top
    ax.invert_yaxis()
    
    plt.tight_layout()
    plt.savefig('charts/top_products.png', dpi=300, bbox_inches='tight')
    print("✅ Chart saved: top_products.png")
    plt.close()

# ============================================
# CHART 5: PRICE DISTRIBUTION (Stacked Bar)
# ============================================
def create_price_distribution_chart(conn):
    """Stacked bar showing revenue & transactions by price category"""
    
    query = """
    SELECT 
        CASE 
            WHEN unit_price < 2 THEN 'Budget (<$2)'
            WHEN unit_price < 5 THEN 'Economy ($2-5)'
            WHEN unit_price < 10 THEN 'Standard ($5-10)'
            ELSE 'Premium (>$10)'
        END as price_category,
        COUNT(*) as num_transactions,
        ROUND(SUM(quantity * unit_price)::NUMERIC, 2) as revenue,
        MIN(unit_price) as min_price
    FROM sales
    WHERE quantity > 0 AND unit_price > 0
    GROUP BY 
        CASE 
            WHEN unit_price < 2 THEN 'Budget (<$2)'
            WHEN unit_price < 5 THEN 'Economy ($2-5)'
            WHEN unit_price < 10 THEN 'Standard ($5-10)'
            ELSE 'Premium (>$10)'
        END
    ORDER BY min_price;
    """
    
    df = execute_query(conn, query)
    
    if df is None:
        return
    
    # Create figure
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Chart 1: Revenue by price category
    colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c']
    bars1 = ax1.bar(df['price_category'], df['revenue'], color=colors, alpha=0.8)
    
    # Add percentage labels
    total_rev = df['revenue'].sum()
    for i, (cat, rev) in enumerate(zip(df['price_category'], df['revenue'])):
        pct = (rev / total_rev * 100)
        ax1.text(i, rev + 30, f'${rev:.0f}\n({pct:.1f}%)', 
                ha='center', va='bottom', fontweight='bold', fontsize=9)
    
    ax1.set_ylabel('Revenue ($)', fontsize=11, fontweight='bold')
    ax1.set_title('Revenue by Price Category', fontsize=12, fontweight='bold')
    ax1.tick_params(axis='x', rotation=15)
    ax1.yaxis.grid(True, alpha=0.3)
    
    # Chart 2: Transaction count by price category
    bars2 = ax2.bar(df['price_category'], df['num_transactions'], color=colors, alpha=0.8)
    
    # Add count labels
    for i, (cat, count) in enumerate(zip(df['price_category'], df['num_transactions'])):
        pct = (count / df['num_transactions'].sum() * 100)
        ax2.text(i, count + 1, f'{count}\n({pct:.1f}%)', 
                ha='center', va='bottom', fontweight='bold', fontsize=9)
    
    ax2.set_ylabel('Number of Transactions', fontsize=11, fontweight='bold')
    ax2.set_title('Transaction Count by Price Category', fontsize=12, fontweight='bold')
    ax2.tick_params(axis='x', rotation=15)
    ax2.yaxis.grid(True, alpha=0.3)
    
    # Main title
    fig.suptitle('Pricing Strategy Analysis - Revenue vs Volume', 
                 fontsize=14, fontweight='bold', y=1.00)
    
    plt.tight_layout()
    plt.savefig('charts/price_distribution.png', dpi=300, bbox_inches='tight')
    print("✅ Chart saved: price_distribution.png")
    plt.close()

# ============================================
# MAIN EXECUTION
# ============================================
def main():
    """Main function to generate all visualizations"""
    
    print("="*60)
    print("E-COMMERCE SALES VISUALIZATION GENERATOR")
    print("="*60)
    print()
    
    # Connect to database
    conn = connect_to_db()
    
    if conn is None:
        print("❌ Cannot proceed without database connection")
        return
    
    print()
    print("Generating visualizations...")
    print("-"*60)
    
    # Generate all charts
    try:
        print("\n1️⃣ Creating Revenue by Country chart...")
        create_revenue_by_country_chart(conn)
        
        print("\n2️⃣ Creating Customer Segments chart...")
        create_customer_segments_chart(conn)
        
        print("\n3️⃣ Creating Daily Sales Trend chart...")
        create_daily_sales_trend_chart(conn)
        
        print("\n4️⃣ Creating Top Products chart...")
        create_top_products_chart(conn)
        
        print("\n5️⃣ Creating Price Distribution chart...")
        create_price_distribution_chart(conn)
        
        print()
        print("="*60)
        print("✅ ALL VISUALIZATIONS GENERATED SUCCESSFULLY!")
        print("="*60)
        print()
        print("📁 Charts saved in: charts/ folder")
        print("📊 Total charts: 5")
        print()
        
    except Exception as e:
        print(f"❌ Error generating charts: {e}")
    
    finally:
        # Close database connection
        conn.close()
        print("✅ Database connection closed")

if __name__ == "__main__":
    main()