# 🛍️ E-Commerce Sales Analysis

> Comprehensive business intelligence analysis using SQL, Python, and Tableau to uncover revenue patterns, customer segments, and $3,500+ growth opportunities in e-commerce transaction data.

<div align="center">

![Tableau Dashboard Preview](tableau/tableau_dashboard_full.png)

</div>

**[🔗 Explore Live Dashboard](https://public.tableau.com/app/profile/yasir.khan5979/viz/EcommerceSalesAnalysisDashboard_17732163550360/E-CommerceSalesAnalysisDashboard)** 

*Click any country on the map, filter by date range, and discover insights interactively*

[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18-blue.svg)](https://www.postgresql.org/)
[![SQL](https://img.shields.io/badge/SQL-Advanced-green.svg)](https://www.postgresql.org/docs/)
[![Python](https://img.shields.io/badge/Python-3.8+-yellow.svg)](https://www.python.org/)
[![Tableau](https://img.shields.io/badge/Tableau-Public-orange.svg)](https://public.tableau.com/)
[![Status](https://img.shields.io/badge/Status-Complete-success.svg)]()

---

## 🎯 Project Overview

End-to-end data analysis project demonstrating SQL proficiency, Python automation, Tableau visualization, and business intelligence skills. Analyzed 100 e-commerce transactions to identify critical business risks and high-ROI growth opportunities.

**📖[You can read full report here!](./ecommerce_analysis.md)**

Project Report Includes:
- Executive summary with key findings
- Detailed analysis with 20+ insights
- Risk assessment and mitigation strategies
- ROI-ranked growth opportunities
- Implementation roadmap
- Complete SQL query documentation

---

## 📊 Project Highlights

**Key Findings:**
- 🚨 **75% geographic concentration** in single market (UK) - critical diversification needed
- 💰 **Top 5 products** drive 28% of revenue - product mix optimization opportunity
- 👥 **VIP customers** (11% of base) generate 30% of revenue - retention priority
- 📉 **90% of revenue** from items under $5 - massive premium tier gap

**Business Impact:**
- Identified **$3,500 annual growth opportunity** (+115% revenue increase)
- Discovered **427% ROI** expansion strategy (Australia market)
- Recommended **$1,200 profit improvement** through strategic initiatives
- Built automated reporting reducing analysis time by 80%

**Tools Used:** SQL (PostgreSQL) • Python (pandas, matplotlib, seaborn) • Tableau Public

---

## 🎯 Business Questions Answered

✅ Which products drive the most revenue?  
✅ What's our customer value distribution?  
✅ Which geographic markets should we prioritize?  
✅ What pricing strategy maximizes profitability?  
✅ How can we reduce business risks?  
✅ Where are the highest ROI growth opportunities?

---

## 💡 Key Insights

### Geographic Analysis
- **United Kingdom:** 75% of revenue ($2,275.88) from 28 customers
- **Australia:** Highest revenue/customer ($158.48) - prime expansion target
- **Risk:** Extreme concentration requires immediate diversification
- **Opportunity:** 6 international markets generating only 25% of revenue

### Customer Segmentation
| Segment | Customers | % of Base | Avg LTV | Revenue | % of Total |
|---------|-----------|-----------|---------|---------|------------|
| VIP (>$200) | 4 | 11% | $226.60 | $906.39 | 30% |
| High ($100-200) | 4 | 11% | $152.07 | $608.26 | 20% |
| Medium ($50-100) | 15 | 42% | $74.86 | $1,122.91 | 37% |
| Low (<$50) | 13 | 36% | $30.65 | $398.46 | 13% |

**Insight:** Healthy pyramid structure - not over-dependent on few customers. Medium segment is growth sweet spot.

### Product Performance
1. **ASSORTED COLOUR BIRD ORNAMENT** - $216.32 (128 units, 2 customers)
2. **PAPER CHAIN KIT 50'S CHRISTMAS** - $204.00 (80 units, 1 customer - B2B opportunity!)
3. **PLASTERS IN TIN STRONGMAN** - $158.40 (96 units, 4 customers - cross-sell potential)

**Insight:** 60% of top products are Christmas items - seasonality risk identified.

### Pricing Strategy
- **Budget (<$2):** 48 transactions, $1,252.80 revenue (41%)
- **Economy ($2-5):** 40 transactions, $1,488.77 revenue (49%)
- **Standard ($5-10):** 8 transactions, $243.45 revenue (8%)
- **Premium (>$10):** 1 transaction, $51.00 revenue (2%)

**Critical Finding:** Premium tier virtually non-existent - untapped 98% opportunity.

---

### Dashboard Features

**5 Interactive Visualizations:**

1. **📍 Geographic Revenue Map**
   - Bubble map showing revenue by country
   - UK dominance immediately visible
   - Australia opportunity highlighted
   - Click any country to filter all charts

2. **🥧 Customer Segmentation Pie Chart**
   - 4 value tiers with percentages
   - VIP vs. Medium segments compared
   - Revenue distribution analysis

3. **📈 Daily Sales Trend**
   - Dual-axis line chart (orders + revenue)
   - December 2010 performance tracking
   - Peak identification (Dec 1st: $1,355)

4. **📊 Top 10 Products Bar Chart**
   - Horizontal bars ranked by revenue
   - Product names and exact values
   - Bird Ornament leads at $216

5. **💰 Pricing Strategy Analysis**
   - Revenue by price category
   - Budget/Economy dominance visible
   - Premium gap clearly shown

---

### Interactive Features

- **🖱️ Click-to-Filter:** Select UK on map → all charts update to show UK-only data
- **📊 Hover Tooltips:** Mouse over any element for detailed information
- **🔄 Real-time Updates:** All visualizations respond to filters dynamically
- **📱 Responsive Design:** Optimized for desktop and tablet viewing
- **💾 Shareable:** Send link to stakeholders for exploration

---

### Business Insights from Dashboard

**Geographic Risk (Map):**
- UK bubble 3x larger than all other countries combined
- Visual proof of concentration risk
- Expansion targets clearly identified

**Customer Value (Pie Chart):**
- VIP segment small but mighty (7% customers = 30% revenue)
- Low-value segment large but underperforming (50% customers = 13% revenue)
- Actionable segmentation for marketing

**Sales Volatility (Trend Line):**
- 450% variance between Dec 1 ($1,355) and Dec 2 ($306)
- No clear weekly pattern
- Suggests need for promotional calendar

**Product Concentration (Bar Chart):**
- Long tail evident - Top 10 only 28% of revenue
- Diverse product mix prevents over-reliance
- Seasonal products need year-round alternatives

**Pricing Gap (Price Chart):**
- Budget+Economy towers over Standard+Premium
- Visual representation of untapped premium market
- Clear strategic directive for product expansion

---

## 📊 Python Data Visualizations

### Static Charts Generated with Python

Automated visualization pipeline using pandas, matplotlib, and seaborn for repeatable reporting.

---

### 1. Geographic Revenue Distribution

![Revenue by Country](charts/revenue_by_country.png)

**Key Insight:** United Kingdom dominates with 75% of revenue ($2,275.88), indicating critical geographic concentration risk. Australia shows highest revenue per customer ($158.48) despite only 2 customers - prime expansion opportunity. International diversification urgent to reduce UK dependency.

---

### 2. Customer Segmentation Analysis

![Customer Segments](charts/customer_segments.png)

**Key Insight:** VIP customers (11% of customer base) generate 30% of total revenue, showing healthy revenue distribution without over-dependency. Medium-value segment ($50-100) represents 42% of customers driving 37% of revenue - optimal target for growth initiatives and upselling campaigns.

---

### 3. Daily Sales Performance Trend

![Daily Sales Trend](charts/daily_sales_trend.png)

**Key Insight:** Revenue peaks on December 1st at $1,355 (45% of total), showing strong start-of-month purchasing pattern. Average daily revenue of $607 with correlation between order volume and revenue. Significant revenue volatility suggests need for promotional calendar to smooth sales distribution.

---

### 4. Top 10 Products by Revenue

![Top Products](charts/top_products.png)

**Key Insight:** Top 10 products generate $841 (28% of total revenue) led by Bird Ornament at $216. High-volume, low-price strategy evident with 3 of top 5 being Christmas items. Product diversification beyond seasonal items recommended to reduce Q4 dependency and stabilize year-round revenue.

---

### 5. Pricing Strategy Analysis

![Price Distribution](charts/price_distribution.png)

**Key Insight:** Budget (<$2) and Economy ($2-5) categories account for 90% of revenue and 91% of transactions. Premium tier (>$10) represents only 1% of transactions and 1.7% of revenue - massive untapped opportunity. Current positioning as value retailer leaves significant margin improvement potential through premium product introduction.

---

## 🛠️ Technologies & Skills

### **Database & Querying**
- PostgreSQL 18
- pgAdmin 4
- Advanced SQL (CTEs, window functions, subqueries)

### **Programming & Analysis**
- Python 3.8+
- pandas (data manipulation & analysis)
- matplotlib (visualization)
- seaborn (statistical graphics)
- psycopg2 (database connectivity)

### **Data Visualization**
- Tableau Public (interactive dashboards)
- Python visualization libraries
- Chart design & storytelling

### **SQL Techniques Demonstrated**
- ✅ Aggregate functions (SUM, COUNT, AVG, ROUND)
- ✅ GROUP BY, ORDER BY, LIMIT
- ✅ CASE statements (conditional logic & segmentation)
- ✅ CTEs (Common Table Expressions)
- ✅ Subqueries & window functions
- ✅ Type casting & precision control
- ✅ Date functions & time-based analysis

### **Data Visualization Skills**
- ✅ Geographic maps (bubble maps, heatmaps)
- ✅ Bar charts (horizontal, vertical, grouped, stacked)
- ✅ Pie charts (segmentation analysis)
- ✅ Line graphs (trend analysis, dual-axis)
- ✅ Interactive dashboards (filters, tooltips, drill-downs)
- ✅ Custom styling & professional formatting
- ✅ Color theory & accessibility

### **Business Analysis**
- Customer segmentation (RFM principles)
- Revenue analysis & forecasting
- Geographic risk assessment
- ROI calculations & prioritization
- Strategic recommendations
- Executive reporting

---

## 📁 Repository Structure
```
ecommerce-sales-analysis/
│
├── README.md                    
├── ecommerce_analysis.md      
├── queries.sql             # All SQL queries used in analysis with sample data
├── visualization.py        # Python visualization automation script
│
├── charts/                      # Python-generated static visualizations
│   ├── revenue_by_country.png
│   ├── customer_segments.png
│   ├── daily_sales_trend.png
│   ├── top_products.png
│   └── price_distribution.png
│
├── tableau/                # Tableau dashboard screenshots
│   └── tableau_dashboard_full.png
│   └── tableau_map.png
│   └── tableau_pricing.png
│   └── tableau_products.png
│   └── tableau_segments.png
│   └── tableau_trend.png

```

---

## 🚀 How to Reproduce This Analysis

### Prerequisites
- PostgreSQL 18+ installed
- pgAdmin 4 (or any SQL client)
- Python 3.8+ with pip
- Tableau Public (free - for dashboard only)

---

### Setup Steps

**1. Clone repository**
```bash
git clone https://github.com/yasirrr05/ecommerce-sales-analysis.git

cd ecommerce-sales-analysis
```

**2. Create database**
```sql
CREATE DATABASE ecommerce_db;
```

**3. Load sample data** *(Sample data is present in queries.sql file)* 

**4. Install Python dependencies**
```bash
pip install pandas matplotlib seaborn psycopg2-binary
```

**5. Generate visualizations**
```bash
python visualization.py
```
*Outputs 5 charts to charts/ folder*

**6. Run analysis queries**
```bash
psql -d ecommerce_db -f queries.sql
```

**7. View Tableau dashboard (optional)**
- Download Tableau Public (free)
- Open the workbook or view live dashboard at link above

---

## 📈 Results Summary

### Dataset Overview
- **Transactions:** 100
- **Customers:** 36 unique
- **Countries:** 7 markets
- **Total Revenue:** $3,036.02
- **Analysis Period:** December 2010
- **Avg Transaction:** $31.30

### Strategic Recommendations (ROI-Ranked)

**Priority 1: Australia Expansion**
- **Investment:** $300 (Google Ads)
- **Expected Return:** $1,580 revenue
- **ROI:** 427%
- **Timeline:** 30 days
- **Risk:** Low

**Priority 2: VIP Retention Program**
- **Investment:** $100 annual (perks, discounts)
- **Protected Revenue:** $906 (30% of total)
- **ROI:** 806%
- **Timeline:** Immediate
- **Risk:** Very Low

**Priority 3: Premium Product Line**
- **Investment:** $200 (inventory)
- **Expected Return:** $640 annual
- **ROI:** 220%
- **Timeline:** 60 days
- **Risk:** Medium

**Priority 4: Bundle Strategy**
- **Investment:** $100 (marketing)
- **Expected Return:** $200
- **ROI:** 100%
- **Timeline:** 14 days
- **Risk:** Low

### Projected Total Impact

**Revenue Growth:** +$3,500 annual (+115%)  
**Risk Reduction:** Geographic concentration 75% → 50%  
**Profit Improvement:** +$1,200 annual (through margin optimization)  
**Customer Retention:** +12% (through VIP program)

---
## 🎓 Skills Demonstrated

Through this project, I demonstrated proficiency in:

**Technical Skills:**
- ✅ **SQL Mastery:** Complex queries with CTEs, window functions, and multi-table operations
- ✅ **Python Programming:** Database connectivity, data manipulation, automation, visualization
- ✅ **Tableau Expertise:** Interactive dashboard design, calculated fields, filters, storytelling
- ✅ **Data Modeling:** Schema design, data validation, integrity checks

**Analytical Skills:**
- ✅ **Business Acumen:** Translating data into actionable insights and revenue opportunities
- ✅ **Risk Analysis:** Identifying concentration risks and mitigation strategies
- ✅ **Strategic Thinking:** ROI-based prioritization of recommendations
- ✅ **Customer Analytics:** Segmentation, lifetime value, retention analysis

**Communication Skills:**
- ✅ **Data Storytelling:** Creating narratives that drive business decisions
- ✅ **Executive Reporting:** Writing 4,000-word professional analysis reports
- ✅ **Visualization Design:** Chart selection, color theory, accessibility
- ✅ **Technical Documentation:** Clear setup instructions and code comments

**Project Management:**
- ✅ **End-to-End Ownership:** From data extraction to final dashboard publication
- ✅ **Tool Selection:** Choosing optimal tools for each task (SQL vs Python vs Tableau)
- ✅ **Quality Assurance:** Data validation, testing, error handling
- ✅ **Version Control:** Git workflow, commit hygiene, documentation

---

## 🤝 Connect With Me

I'm actively seeking **Data Analyst** opportunities where I can apply my SQL, Python, and Tableau skills to drive business value through data-driven insights.

**Open to:**
- Full-time Data Analyst positions
- Internships in Business Intelligence
- Freelance analytics projects
- Collaboration on open-source data projects
---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

Feel free to use this code for learning purposes. If you use this project in your portfolio, please provide attribution.

---

## 🙏 Acknowledgments

- Dataset inspired by [UCI Machine Learning Repository's Online Retail Dataset](https://archive.ics.uci.edu/ml/datasets/online+retail)
- Analysis framework based on data analyst best practices
- SQL techniques learned through project-based learning approach
- Visualization design inspired by data storytelling principles
- Special thanks to the data analytics community for inspiration and guidance

---

## ⭐ Show Your Support

If you found this analysis helpful or learned something from the code:

- **Star this repository** ⭐
- **Fork it** to build your own version 🍴
- **Share it** with others learning data analytics 📢
- **Connect with me** on LinkedIn 🤝

**Thank you for visiting!** 🙏

---


