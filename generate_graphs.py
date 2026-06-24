import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def load_data():
    dataset_path = os.path.join('dataset', 'car_sales_dataset.csv')
    if not os.path.exists(dataset_path):
        raise FileNotFoundError(
            f"Dataset not found: {dataset_path}. Run generate_dataset.py first to create the car sales dataset."
        )
    df = pd.read_csv(dataset_path)
    return df.drop_duplicates().dropna()


def generate_all_graphs(df):
    os.makedirs('static/images', exist_ok=True)

    sns.set_style('whitegrid')
    plt.rcParams['figure.figsize'] = (10, 6)

    plt.figure()
    brand_counts = df['Car_Brand'].value_counts().sort_values(ascending=False)
    sns.barplot(x=brand_counts.index, y=brand_counts.values, palette='tab10')
    plt.title('Car Brand Distribution')
    plt.xlabel('Brand')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig('static/images/brand_distribution.png')
    plt.close()

    plt.figure(figsize=(12, 6))
    model_sales = df.groupby('Car_Model')['Sales'].sum().sort_values(ascending=False).head(10)
    sns.barplot(x=model_sales.values, y=model_sales.index, palette='viridis')
    plt.title('Top 10 Car Models by Total Sales')
    plt.xlabel('Total Sales')
    plt.ylabel('Car Model')
    plt.tight_layout()
    plt.savefig('static/images/top_models_sales.png')
    plt.close()

    plt.figure()
    fuel_counts = df['Fuel_Type'].value_counts()
    sns.barplot(x=fuel_counts.index, y=fuel_counts.values, palette='pastel')
    plt.title('Fuel Type Distribution')
    plt.xlabel('Fuel Type')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig('static/images/fuel_type_distribution.png')
    plt.close()

    plt.figure()
    region_counts = df['Region'].value_counts()
    sns.barplot(x=region_counts.index, y=region_counts.values, palette='Set2')
    plt.title('Sales Region Distribution')
    plt.xlabel('Region')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig('static/images/region_distribution.png')
    plt.close()

    plt.figure()
    sns.histplot(df['Price'], bins=30, kde=True, color='#4c72b0')
    plt.title('Price Distribution')
    plt.xlabel('Price ($)')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig('static/images/price_distribution.png')
    plt.close()

    plt.figure()
    sns.histplot(df['Mileage'], bins=30, kde=True, color='#55a868')
    plt.title('Mileage Distribution')
    plt.xlabel('Mileage')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig('static/images/mileage_distribution.png')
    plt.close()

    plt.figure()
    sns.scatterplot(data=df, x='Price', y='Sales', hue='Fuel_Type', alpha=0.7)
    plt.title('Sales vs Price')
    plt.xlabel('Price ($)')
    plt.ylabel('Sales')
    plt.legend(title='Fuel Type', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig('static/images/sales_vs_price.png')
    plt.close()

    plt.figure()
    sns.scatterplot(data=df, x='Horsepower', y='Price', hue='Transmission', alpha=0.7)
    plt.title('Horsepower vs Price')
    plt.xlabel('Horsepower')
    plt.ylabel('Price ($)')
    plt.legend(title='Transmission', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig('static/images/horsepower_vs_price.png')
    plt.close()

    plt.figure()
    year_sales = df.groupby('Year')['Sales'].sum().reset_index()
    sns.lineplot(data=year_sales, x='Year', y='Sales', marker='o')
    plt.title('Total Sales by Year')
    plt.xlabel('Year')
    plt.ylabel('Sales')
    plt.tight_layout()
    plt.savefig('static/images/sales_by_year.png')
    plt.close()

    plt.figure(figsize=(10, 8))
    numeric_cols = ['Year', 'Price', 'Mileage', 'Engine_Size', 'Horsepower', 'Sales']
    corr = df[numeric_cols].corr()
    sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', square=True)
    plt.title('Car Sales Correlation Heatmap')
    plt.tight_layout()
    plt.savefig('static/images/correlation_heatmap.png')
    plt.close()

    print('All car sales dashboard graphs generated successfully!')


if __name__ == '__main__':
    print('Loading data...')
    df = load_data()

    print('Generating graphs...')
    generate_all_graphs(df)
