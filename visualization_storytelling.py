import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Read the cleaned dataset
print("Loading cleaned Superstore dataset...")
df = pd.read_csv('cleaned_superstore.csv')

# Convert date columns back to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Create a comprehensive visualization dashboard
fig = plt.figure(figsize=(20, 24))

# 1. Sales Trend Over Time (Line Chart)
plt.subplot(4, 3, 1)
monthly_sales = df.groupby(df['Order Date'].dt.to_period('M'))['Sales'].sum()
monthly_sales.plot(kind='line', marker='o', linewidth=2, markersize=4)
plt.title('Monthly Sales Trend (2014-2017)', fontsize=14, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Sales ($)')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

# 2. Profit by Category (Bar Chart)
plt.subplot(4, 3, 2)
category_profit = df.groupby('Category')['Profit'].sum().sort_values(ascending=True)
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
category_profit.plot(kind='barh', color=colors)
plt.title('Total Profit by Category', fontsize=14, fontweight='bold')
plt.xlabel('Profit ($)')
plt.ylabel('Category')
plt.grid(True, alpha=0.3)

# 3. Sales by Region (Pie Chart)
plt.subplot(4, 3, 3)
region_sales = df.groupby('Region')['Sales'].sum()
plt.pie(region_sales.values, labels=region_sales.index, autopct='%1.1f%%', startangle=90)
plt.title('Sales Distribution by Region', fontsize=14, fontweight='bold')

# 4. Profit vs Sales Scatter Plot
plt.subplot(4, 3, 4)
plt.scatter(df['Sales'], df['Profit'], alpha=0.6, s=30)
plt.title('Profit vs Sales Correlation', fontsize=14, fontweight='bold')
plt.xlabel('Sales ($)')
plt.ylabel('Profit ($)')
plt.grid(True, alpha=0.3)

# Add trend line
z = np.polyfit(df['Sales'], df['Profit'], 1)
p = np.poly1d(z)
plt.plot(df['Sales'], p(df['Sales']), "r--", alpha=0.8)

# 5. Top 10 Products by Sales (Horizontal Bar)
plt.subplot(4, 3, 5)
top_products = df.groupby('Product Name')['Sales'].sum().nlargest(10)
top_products.plot(kind='barh', color='skyblue')
plt.title('Top 10 Products by Sales', fontsize=14, fontweight='bold')
plt.xlabel('Sales ($)')
plt.ylabel('Product Name')
plt.grid(True, alpha=0.3)

# 6. Discount Impact on Profit (Box Plot)
plt.subplot(4, 3, 6)
df['Discount_Category'] = pd.cut(df['Discount'], bins=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 1], 
                                labels=['0-10%', '10-20%', '20-30%', '30-40%', '40-50%', '50%+'])
df.boxplot(column='Profit', by='Discount_Category', ax=plt.gca())
plt.title('Profit Distribution by Discount Level', fontsize=14, fontweight='bold')
plt.suptitle('')  # Remove default title
plt.xlabel('Discount Level')
plt.ylabel('Profit ($)')
plt.xticks(rotation=45)

# 7. Customer Segment Analysis (Stacked Bar)
plt.subplot(4, 3, 7)
segment_region = df.groupby(['Segment', 'Region'])['Sales'].sum().unstack()
segment_region.plot(kind='bar', stacked=True)
plt.title('Sales by Customer Segment and Region', fontsize=14, fontweight='bold')
plt.xlabel('Customer Segment')
plt.ylabel('Sales ($)')
plt.legend(title='Region')
plt.xticks(rotation=45)

# 8. Monthly Sales Heatmap
plt.subplot(4, 3, 8)
monthly_region = df.groupby([df['Order Date'].dt.month, 'Region'])['Sales'].sum().unstack()
sns.heatmap(monthly_region, annot=True, fmt='.0f', cmap='YlOrRd')
plt.title('Monthly Sales Heatmap by Region', fontsize=14, fontweight='bold')
plt.xlabel('Region')
plt.ylabel('Month')

# 9. Ship Mode Performance (Bar Chart)
plt.subplot(4, 3, 9)
ship_mode_metrics = df.groupby('Ship Mode').agg({
    'Sales': 'sum',
    'Profit': 'sum',
    'Order ID': 'count'
}).rename(columns={'Order ID': 'Order Count'})
ship_mode_metrics['Profit_Margin'] = (ship_mode_metrics['Profit'] / ship_mode_metrics['Sales']) * 100

ax1 = plt.gca()
ax2 = ax1.twinx()
ship_mode_metrics['Sales'].plot(kind='bar', ax=ax1, color='lightblue', alpha=0.7)
ship_mode_metrics['Profit_Margin'].plot(kind='line', ax=ax2, color='red', marker='o')
ax1.set_title('Ship Mode Performance', fontsize=14, fontweight='bold')
ax1.set_xlabel('Ship Mode')
ax1.set_ylabel('Sales ($)', color='blue')
ax2.set_ylabel('Profit Margin (%)', color='red')
ax1.tick_params(axis='x', rotation=45)

# 10. Sub-Category Performance (Horizontal Bar)
plt.subplot(4, 3, 10)
subcategory_performance = df.groupby('Sub-Category').agg({
    'Sales': 'sum',
    'Profit': 'sum'
}).sort_values('Sales', ascending=True)
subcategory_performance['Profit_Margin'] = (subcategory_performance['Profit'] / subcategory_performance['Sales']) * 100

# Color code by profit margin
colors = ['red' if x < 0 else 'green' if x > 10 else 'orange' for x in subcategory_performance['Profit_Margin']]
subcategory_performance['Sales'].plot(kind='barh', color=colors)
plt.title('Sub-Category Sales Performance', fontsize=14, fontweight='bold')
plt.xlabel('Sales ($)')
plt.ylabel('Sub-Category')
plt.grid(True, alpha=0.3)

# 11. Year-over-Year Growth
plt.subplot(4, 3, 11)
yearly_sales = df.groupby('Year')['Sales'].sum()
yearly_profit = df.groupby('Year')['Profit'].sum()

ax1 = plt.gca()
ax2 = ax1.twinx()
yearly_sales.plot(kind='bar', ax=ax1, color='lightgreen', alpha=0.7)
yearly_profit.plot(kind='line', ax=ax2, color='purple', marker='o', linewidth=2)
ax1.set_title('Year-over-Year Performance', fontsize=14, fontweight='bold')
ax1.set_xlabel('Year')
ax1.set_ylabel('Sales ($)', color='green')
ax2.set_ylabel('Profit ($)', color='purple')

# 12. Customer Analysis
plt.subplot(4, 3, 12)
customer_metrics = df.groupby('Customer ID').agg({
    'Sales': 'sum',
    'Order ID': 'nunique',
    'Profit': 'sum'
}).rename(columns={'Order ID': 'Order_Count'})

# Top customers by sales
top_customers = customer_metrics.nlargest(5, 'Sales')
plt.scatter(top_customers['Order_Count'], top_customers['Sales'], 
           s=top_customers['Profit']*10, alpha=0.7, c='gold')
plt.title('Top 5 Customers Analysis', fontsize=14, fontweight='bold')
plt.xlabel('Number of Orders')
plt.ylabel('Total Sales ($)')
plt.grid(True, alpha=0.3)

# Add customer labels
for idx, (customer_id, data) in enumerate(top_customers.iterrows()):
    plt.annotate(f'Cust {idx+1}', (data['Order_Count'], data['Sales']), 
                xytext=(5, 5), textcoords='offset points', fontsize=8)

plt.tight_layout()
plt.savefig('superstore_dashboard.png', dpi=300, bbox_inches='tight')
print("Dashboard saved as 'superstore_dashboard.png'")

# Create insights summary
print("\n" + "="*80)
print("SUPERSTORE DATA ANALYSIS - KEY INSIGHTS")
print("="*80)

# 1. Overall Performance
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
profit_margin = (total_profit / total_sales) * 100
print(f"\n1. OVERALL PERFORMANCE:")
print(f"   • Total Sales: ${total_sales:,.2f}")
print(f"   • Total Profit: ${total_profit:,.2f}")
print(f"   • Overall Profit Margin: {profit_margin:.2f}%")

# 2. Best Performing Categories
print(f"\n2. CATEGORY PERFORMANCE:")
for category in df['Category'].unique():
    cat_sales = df[df['Category'] == category]['Sales'].sum()
    cat_profit = df[df['Category'] == category]['Profit'].sum()
    cat_margin = (cat_profit / cat_sales) * 100
    print(f"   • {category}: Sales ${cat_sales:,.2f}, Profit ${cat_profit:,.2f}, Margin {cat_margin:.2f}%")

# 3. Regional Analysis
print(f"\n3. REGIONAL PERFORMANCE:")
for region in df['Region'].unique():
    reg_sales = df[df['Region'] == region]['Sales'].sum()
    reg_profit = df[df['Region'] == region]['Profit'].sum()
    reg_margin = (reg_profit / reg_sales) * 100
    print(f"   • {region}: Sales ${reg_sales:,.2f}, Profit ${reg_profit:,.2f}, Margin {reg_margin:.2f}%")

# 4. Customer Segment Analysis
print(f"\n4. CUSTOMER SEGMENT ANALYSIS:")
for segment in df['Segment'].unique():
    seg_sales = df[df['Segment'] == segment]['Sales'].sum()
    seg_profit = df[df['Segment'] == segment]['Profit'].sum()
    seg_margin = (seg_profit / seg_sales) * 100
    print(f"   • {segment}: Sales ${seg_sales:,.2f}, Profit ${seg_profit:,.2f}, Margin {seg_margin:.2f}%")

# 5. Discount Impact
print(f"\n5. DISCOUNT IMPACT ANALYSIS:")
no_discount = df[df['Discount'] == 0]
with_discount = df[df['Discount'] > 0]

no_disc_margin = (no_discount['Profit'].sum() / no_discount['Sales'].sum()) * 100
with_disc_margin = (with_discount['Profit'].sum() / with_discount['Sales'].sum()) * 100

print(f"   • Orders without discount: {len(no_discount)} ({len(no_discount)/len(df)*100:.1f}%)")
print(f"   • Orders with discount: {len(with_discount)} ({len(with_discount)/len(df)*100:.1f}%)")
print(f"   • Profit margin without discount: {no_disc_margin:.2f}%")
print(f"   • Profit margin with discount: {with_disc_margin:.2f}%")

# 6. Time-based Insights
print(f"\n6. TIME-BASED INSIGHTS:")
yearly_growth = df.groupby('Year')['Sales'].sum()
for year in sorted(yearly_growth.index):
    if year > min(yearly_growth.index):
        growth = ((yearly_growth[year] - yearly_growth[year-1]) / yearly_growth[year-1]) * 100
        print(f"   • {year}: Sales ${yearly_growth[year]:,.2f} (Growth: {growth:+.1f}%)")
    else:
        print(f"   • {year}: Sales ${yearly_growth[year]:,.2f} (Baseline)")

# 7. Recommendations
print(f"\n7. STRATEGIC RECOMMENDATIONS:")
print(f"   • Focus on {df.groupby('Category')['Profit'].sum().idxmax()} category for highest profitability")
print(f"   • Target {df.groupby('Region')['Sales'].sum().idxmax()} region for sales growth")
print(f"   • Optimize discount strategy to improve profit margins")
print(f"   • Enhance customer experience for {df.groupby('Segment')['Sales'].sum().idxmax()} segment")

print("\n" + "="*80)
print("VISUALIZATION STORYTELLING COMPLETE")
print("="*80) 