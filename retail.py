import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

try:
    df = pd.read_csv('train.csv')
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print("Error: 'train.csv' not found. Please ensure the file is in the correct directory.")
    exit()

print("Initial Dataset Info:")
df.info()

print("\nChecking for missing values:")
print(df.isnull().sum())

df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y')
df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='%d/%m/%Y')

df.drop_duplicates(inplace=True)

print("\nData cleaning and preparation complete.")

df['Month'] = df['Order Date'].dt.month
holiday_months = [11, 12]

holiday_sales = df[df['Month'].isin(holiday_months)]['Sales'].sum()
non_holiday_sales = df[~df['Month'].isin(holiday_months)]['Sales'].sum()

avg_non_holiday_monthly_sales = non_holiday_sales / 10
avg_holiday_monthly_sales = holiday_sales / 2

revenue_increase = ((avg_holiday_monthly_sales - avg_non_holiday_monthly_sales) / avg_non_holiday_monthly_sales) * 100

print("\n--- Holiday Revenue Analysis ---")
print(f"Total Holiday Sales (Nov-Dec): ${holiday_sales:,.2f}")
print(f"Total Non-Holiday Sales: ${non_holiday_sales:,.2f}")
print(f"Average Monthly Holiday Sales: ${avg_holiday_monthly_sales:,.2f}")
print(f"Average Monthly Non-Holiday Sales: ${avg_non_holiday_monthly_sales:,.2f}")
print(f"Holiday revenue increase: {revenue_increase:.2f}%")

top_products = df.groupby('Product Name')['Sales'].sum().nlargest(10)

print("\n--- Top 10 Best-Selling Products ---")
print(top_products)

top_subcategories = df.groupby('Sub-Category')['Sales'].sum().nlargest(5)

print("\n--- Top 5 Sub-Categories by Sales ---")
print(top_subcategories)

monthly_sales = df.set_index('Order Date').resample('M')['Sales'].sum()

print("\n--- Monthly Sales Trends ---")
print(monthly_sales)

sns.set(style="whitegrid")

plt.figure(figsize=(12, 8))
sns.barplot(x=top_products.values, y=top_products.index, palette="viridis")
plt.title('Top 10 Best-Selling Products', fontsize=16)
plt.xlabel('Sales', fontsize=12)
plt.ylabel('Product Name', fontsize=12)
plt.tight_layout()
plt.savefig('top_products.png')
print("\nSaved 'top_products.png'")

plt.figure(figsize=(10, 6))
sns.barplot(x=top_subcategories.index, y=top_subcategories.values, palette="plasma")
plt.title('Top 5 Sub-Categories by Sales', fontsize=16)
plt.xlabel('Sub-Category', fontsize=12)
plt.ylabel('Total Sales', fontsize=12)
plt.tight_layout()
plt.savefig('top_subcategories.png')
print("Saved 'top_subcategories.png'")

plt.figure(figsize=(14, 7))
plt.plot(monthly_sales.index, monthly_sales.values, label='Monthly Sales')

rolling_mean = monthly_sales.rolling(window=12).mean()
plt.plot(rolling_mean.index, rolling_mean.values, label='12-Month Moving Average', color='orange')

plt.title('Monthly Sales Trends', fontsize=16)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Sales', fontsize=12)
plt.legend()
plt.tight_layout()
plt.savefig('monthly_sales_trends.png')
print("Saved 'monthly_sales_trends.png'")
