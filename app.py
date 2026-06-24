import os

from flask import Flask, render_template, request
import pandas as pd
import numpy as np

app = Flask(__name__)

def load_and_preprocess_data():
    dataset_path = os.path.join(app.root_path, 'dataset', 'car_sales_dataset.csv')
    df = pd.read_csv(dataset_path)
    df = df.drop_duplicates().dropna()
    return df


def calculate_summary_stats(df):
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    return {
        'mean': df[numeric_cols].mean().to_dict(),
        'median': df[numeric_cols].median().to_dict(),
        'min': df[numeric_cols].min().to_dict(),
        'max': df[numeric_cols].max().to_dict(),
        'std': df[numeric_cols].std().to_dict()
    }


def calculate_kpis(df):
    return {
        'total_records': len(df),
        'avg_price': round(df['Price'].mean(), 0),
        'avg_mileage': round(df['Mileage'].mean(), 1),
        'avg_sales': round(df['Sales'].mean(), 0),
        'avg_horsepower': round(df['Horsepower'].mean(), 0),
        'avg_engine_size': round(df['Engine_Size'].mean(), 1),
        'electric_share': round((df['Fuel_Type'] == 'Electric').mean() * 100, 1)
    }


@app.route('/')
def index():
    df = load_and_preprocess_data()

    brand_filter = request.args.get('brand', '')
    model_filter = request.args.get('model', '')
    fuel_filter = request.args.get('fuel_type', '')
    transmission_filter = request.args.get('transmission', '')
    region_filter = request.args.get('region', '')
    year_min = request.args.get('year_min', '')
    year_max = request.args.get('year_max', '')
    price_min = request.args.get('price_min', '')
    price_max = request.args.get('price_max', '')
    sales_min = request.args.get('sales_min', '')
    sales_max = request.args.get('sales_max', '')

    filtered_df = df.copy()

    if brand_filter:
        filtered_df = filtered_df[filtered_df['Car_Brand'] == brand_filter]
    if model_filter:
        filtered_df = filtered_df[filtered_df['Car_Model'] == model_filter]
    if fuel_filter:
        filtered_df = filtered_df[filtered_df['Fuel_Type'] == fuel_filter]
    if transmission_filter:
        filtered_df = filtered_df[filtered_df['Transmission'] == transmission_filter]
    if region_filter:
        filtered_df = filtered_df[filtered_df['Region'] == region_filter]
    if year_min:
        filtered_df = filtered_df[filtered_df['Year'] >= int(year_min)]
    if year_max:
        filtered_df = filtered_df[filtered_df['Year'] <= int(year_max)]
    if price_min:
        filtered_df = filtered_df[filtered_df['Price'] >= int(price_min)]
    if price_max:
        filtered_df = filtered_df[filtered_df['Price'] <= int(price_max)]
    if sales_min:
        filtered_df = filtered_df[filtered_df['Sales'] >= int(sales_min)]
    if sales_max:
        filtered_df = filtered_df[filtered_df['Sales'] <= int(sales_max)]

    kpis = calculate_kpis(filtered_df)
    summary_stats = calculate_summary_stats(filtered_df)
    top_records = filtered_df.head(20).to_dict('records')

    brands = sorted(df['Car_Brand'].unique())
    models = sorted(df['Car_Model'].unique())
    fuel_types = sorted(df['Fuel_Type'].unique())
    transmissions = sorted(df['Transmission'].unique())
    regions = sorted(df['Region'].unique())

    return render_template(
        'index.html',
        kpis=kpis,
        summary_stats=summary_stats,
        top_records=top_records,
        brands=brands,
        models=models,
        fuel_types=fuel_types,
        transmissions=transmissions,
        regions=regions,
        filters={
            'brand': brand_filter,
            'model': model_filter,
            'fuel_type': fuel_filter,
            'transmission': transmission_filter,
            'region': region_filter,
            'year_min': year_min,
            'year_max': year_max,
            'price_min': price_min,
            'price_max': price_max,
            'sales_min': sales_min,
            'sales_max': sales_max
        }
    )


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
