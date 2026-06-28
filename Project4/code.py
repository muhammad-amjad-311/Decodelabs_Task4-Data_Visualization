import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Dataset load karo
# Ye change karo
df = pd.read_excel('Dataset for Data Analytics (1).xlsx')

# CouponCode fix
df['CouponCode'] = df['CouponCode'].fillna('No Coupon')

# ============================================
# Chart 1: Bar Chart — Payment Method
# ============================================
plt.figure(figsize=(8,5))
df['PaymentMethod'].value_counts().plot(kind='bar', color='steelblue')
plt.title('Orders by Payment Method')
plt.xlabel('Payment Method')
plt.ylabel('Number of Orders')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('chart1_payment.png')
plt.show()

# ============================================
# Chart 2: Pie Chart — Order Status
# ============================================
plt.figure(figsize=(7,7))
df['OrderStatus'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title('Order Status Distribution')
plt.ylabel('')
plt.savefig('chart2_orderstatus.png')
plt.show()

# ============================================
# Chart 3: Line Chart — Sales Over Time
# ============================================
plt.figure(figsize=(10,5))
df['Date'] = pd.to_datetime(df['Date'])
df.set_index('Date')['TotalPrice'].resample('ME').sum().plot(kind='line', color='green')
plt.title('Monthly Sales Revenue')
plt.xlabel('Month')
plt.ylabel('Total Revenue')
plt.tight_layout()
plt.savefig('chart3_sales_trend.png')
plt.show()

# ============================================
# Chart 4: Histogram — TotalPrice Distribution
# ============================================
plt.figure(figsize=(8,5))
df['TotalPrice'].plot(kind='hist', bins=30, color='orange', edgecolor='black')
plt.title('TotalPrice Distribution')
plt.xlabel('Total Price')
plt.savefig('chart4_histogram.png')
plt.show()

# ============================================
# Chart 5: Box Plot — Outliers
# ============================================
plt.figure(figsize=(8,5))
sns.boxplot(x=df['TotalPrice'], color='lightblue')
plt.title('TotalPrice Box Plot — Outliers')
plt.savefig('chart5_boxplot.png')
plt.show()

print("All charts saved!")