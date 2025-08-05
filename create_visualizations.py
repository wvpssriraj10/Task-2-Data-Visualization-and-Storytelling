import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# Load data
df = pd.read_csv('cleaned_superstore.csv')
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Create dashboard
fig, axes = plt.subplots(3, 3, figsize=(18, 15))
fig.suptitle('Superstore Data Analysis Dashboard', fontsize=20, fontweight='bold')

# 1. Sales Trend
monthly_sales = df.groupby(df['Order Date'].dt.to_period('M'))['Sales'].sum()
axes[0,0].plot(range(len(monthly_sales)), monthly_sales.values, marker='o')
axes[0,0].set_title('Monthly Sales Trend')
axes[0,0].set_xlabel('Month')
axes[0,0].set_ylabel('Sales ($)')
axes[0,0].grid(True, alpha=0.3)

# 2. Category Performance
category_profit = df.groupby('Category')['Profit'].sum()
axes[0,1].bar(category_profit.index, category_profit.values, color=['red', 'blue', 'green'])
axes[0,1].set_title('Profit by Category')
axes[0,1].set_ylabel('Profit ($)')
axes[0,1].tick_params(axis='x', rotation=45)

# 3. Regional Sales
region_sales = df.groupby('Region')['Sales'].sum()
axes[0,2].pie(region_sales.values, labels=region_sales.index, autopct='%1.1f%%')
axes[0,2].set_title('Sales by Region')

# 4. Profit vs Sales
axes[1,0].scatter(df['Sales'], df['Profit'], alpha=0.6)
axes[1,0].set_title('Profit vs Sales')
axes[1,0].set_xlabel('Sales ($)')
axes[1,0].set_ylabel('Profit ($)')
axes[1,0].grid(True, alpha=0.3)

# 5. Top Products
top_products = df.groupby('Product Name')['Sales'].sum().nlargest(10)
axes[1,1].barh(range(len(top_products)), top_products.values)
axes[1,1].set_yticks(range(len(top_products)))
axes[1,1].set_yticklabels([name[:20] + '...' if len(name) > 20 else name for name in top_products.index])
axes[1,1].set_title('Top 10 Products by Sales')
axes[1,1].set_xlabel('Sales ($)')

# 6. Segment Analysis
segment_sales = df.groupby('Segment')['Sales'].sum()
axes[1,2].bar(segment_sales.index, segment_sales.values, color=['orange', 'purple', 'brown'])
axes[1,2].set_title('Sales by Customer Segment')
axes[1,2].set_ylabel('Sales ($)')

# 7. Discount Impact
df['Discount_Cat'] = pd.cut(df['Discount'], bins=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 1], 
                           labels=['0-10%', '10-20%', '20-30%', '30-40%', '40-50%', '50%+'])
discount_profit = df.groupby('Discount_Cat')['Profit'].mean()
axes[2,0].bar(range(len(discount_profit)), discount_profit.values)
axes[2,0].set_title('Average Profit by Discount Level')
axes[2,0].set_xlabel('Discount Level')
axes[2,0].set_ylabel('Average Profit ($)')
axes[2,0].set_xticks(range(len(discount_profit)))
axes[2,0].set_xticklabels(discount_profit.index, rotation=45)

# 8. Yearly Performance
yearly_sales = df.groupby('Year')['Sales'].sum()
yearly_profit = df.groupby('Year')['Profit'].sum()
ax1 = axes[2,1]
ax2 = ax1.twinx()
ax1.bar(yearly_sales.index, yearly_sales.values, alpha=0.7, label='Sales')
ax2.plot(yearly_profit.index, yearly_profit.values, 'r-o', label='Profit')
ax1.set_title('Yearly Performance')
ax1.set_xlabel('Year')
ax1.set_ylabel('Sales ($)')
ax2.set_ylabel('Profit ($)')

# 9. Ship Mode Analysis
ship_mode_sales = df.groupby('Ship Mode')['Sales'].sum()
axes[2,2].bar(ship_mode_sales.index, ship_mode_sales.values, color=['lightblue', 'lightgreen', 'lightcoral', 'lightyellow'])
axes[2,2].set_title('Sales by Ship Mode')
axes[2,2].set_ylabel('Sales ($)')
axes[2,2].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('superstore_dashboard.png', dpi=300, bbox_inches='tight')
print("Dashboard saved as 'superstore_dashboard.png'")

# Generate insights
print("\n" + "="*60)
print("KEY BUSINESS INSIGHTS")
print("="*60)

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
profit_margin = (total_profit / total_sales) * 100

print(f"\n1. Overall Performance:")
print(f"   Total Sales: ${total_sales:,.2f}")
print(f"   Total Profit: ${total_profit:,.2f}")
print(f"   Profit Margin: {profit_margin:.2f}%")

print(f"\n2. Category Analysis:")
for category in df['Category'].unique():
    cat_sales = df[df['Category'] == category]['Sales'].sum()
    cat_profit = df[df['Category'] == category]['Profit'].sum()
    cat_margin = (cat_profit / cat_sales) * 100
    print(f"   {category}: Sales ${cat_sales:,.2f}, Profit ${cat_profit:,.2f}, Margin {cat_margin:.2f}%")

print(f"\n3. Regional Performance:")
for region in df['Region'].unique():
    reg_sales = df[df['Region'] == region]['Sales'].sum()
    reg_profit = df[df['Region'] == region]['Profit'].sum()
    reg_margin = (reg_profit / reg_sales) * 100
    print(f"   {region}: Sales ${reg_sales:,.2f}, Profit ${reg_profit:,.2f}, Margin {reg_margin:.2f}%")

print(f"\n4. Customer Segment Analysis:")
for segment in df['Segment'].unique():
    seg_sales = df[df['Segment'] == segment]['Sales'].sum()
    seg_profit = df[df['Segment'] == segment]['Profit'].sum()
    seg_margin = (seg_profit / seg_sales) * 100
    print(f"   {segment}: Sales ${seg_sales:,.2f}, Profit ${seg_profit:,.2f}, Margin {seg_margin:.2f}%")

print(f"\n5. Strategic Recommendations:")
best_category = df.groupby('Category')['Profit'].sum().idxmax()
best_region = df.groupby('Region')['Sales'].sum().idxmax()
best_segment = df.groupby('Segment')['Sales'].sum().idxmax()

print(f"   • Focus on {best_category} category for highest profitability")
print(f"   • Target {best_region} region for sales growth")
print(f"   • Enhance {best_segment} segment customer experience")
print(f"   • Optimize discount strategy to improve margins") 