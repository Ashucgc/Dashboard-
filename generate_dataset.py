import csv
import os
import random


def generate_car_sales_dataset(num_records=10000):
    random.seed(42)

    brands = ['Toyota', 'Honda', 'Ford', 'BMW', 'Audi', 'Hyundai', 'Kia', 'Chevrolet', 'Nissan', 'Tesla']
    models = {
        'Toyota': ['Corolla', 'Camry', 'RAV4', 'Prius'],
        'Honda': ['Civic', 'Accord', 'CR-V', 'Fit'],
        'Ford': ['Focus', 'Fusion', 'Escape', 'Mustang'],
        'BMW': ['3 Series', '5 Series', 'X3', 'X5'],
        'Audi': ['A3', 'A4', 'Q5', 'Q7'],
        'Hyundai': ['Elantra', 'Sonata', 'Tucson', 'Santa Fe'],
        'Kia': ['Rio', 'Forte', 'Sportage', 'Sorento'],
        'Chevrolet': ['Cruze', 'Malibu', 'Equinox', 'Tahoe'],
        'Nissan': ['Sentra', 'Altima', 'Rogue', 'Leaf'],
        'Tesla': ['Model 3', 'Model S', 'Model X', 'Model Y']
    }
    fuel_types = ['Petrol', 'Diesel', 'Electric', 'Hybrid']
    transmissions = ['Automatic', 'Manual']
    regions = ['North', 'South', 'East', 'West', 'Central']
    colors = ['Black', 'White', 'Silver', 'Blue', 'Red', 'Gray', 'Green']

    base_price_model = {
        'Corolla': 21000, 'Camry': 28000, 'RAV4': 32000, 'Prius': 26000,
        'Civic': 22000, 'Accord': 29000, 'CR-V': 31000, 'Fit': 17000,
        'Focus': 19000, 'Fusion': 25000, 'Escape': 28000, 'Mustang': 36000,
        '3 Series': 45000, '5 Series': 54000, 'X3': 43000, 'X5': 61000,
        'A3': 34000, 'A4': 39000, 'Q5': 52000, 'Q7': 67000,
        'Elantra': 21000, 'Sonata': 25000, 'Tucson': 29000, 'Santa Fe': 36000,
        'Rio': 17000, 'Forte': 19000, 'Sportage': 28000, 'Sorento': 34000,
        'Cruze': 21000, 'Malibu': 24000, 'Equinox': 30000, 'Tahoe': 52000,
        'Sentra': 20000, 'Altima': 26000, 'Rogue': 30000, 'Leaf': 32000,
        'Model 3': 42000, 'Model S': 90000, 'Model X': 100000, 'Model Y': 56000
    }

    rows = []
    for i in range(1, num_records + 1):
        brand = random.choice(brands)
        model = random.choice(models[brand])
        year = random.randint(2015, 2024)
        fuel = random.choices(fuel_types, weights=[45, 25, 15, 15], k=1)[0]
        transmission = random.choices(transmissions, weights=[70, 30], k=1)[0]
        region = random.choices(regions, weights=[22, 22, 20, 18, 18], k=1)[0]
        color = random.choice(colors)
        base_price = base_price_model[model]
        price = int(round(base_price * random.uniform(0.85, 1.25), -2))
        mileage = round(max(10.0, min(80.0, random.gauss(30, 7) * (1.2 if fuel == 'Electric' else 1.0))), 1)
        engine_size = 0.0 if fuel == 'Electric' else round(max(1.0, min(6.0, random.gauss(2.5, 0.7))), 1)
        horsepower = int(round(max(150, min(1020, (engine_size * random.uniform(55, 80)) if fuel != 'Electric' else random.gauss(350, 120)))))
        sales = int(max(20, min(1200, round((random.gauss(400, 140) - (price / 200)) * (1.07 if region == 'South' else 1.0) * (0.85 if fuel == 'Electric' else 1.0) * (1.1 if brand == 'Toyota' else 1.0)))))

        rows.append({
            'Car_ID': f'C{i:06d}',
            'Car_Brand': brand,
            'Car_Model': model,
            'Year': year,
            'Fuel_Type': fuel,
            'Transmission': transmission,
            'Region': region,
            'Color': color,
            'Price': price,
            'Mileage': mileage,
            'Engine_Size': engine_size,
            'Horsepower': horsepower,
            'Sales': sales
        })

    return rows


def save_dataset(rows, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fieldnames = ['Car_ID', 'Car_Brand', 'Car_Model', 'Year', 'Fuel_Type', 'Transmission', 'Region', 'Color', 'Price', 'Mileage', 'Engine_Size', 'Horsepower', 'Sales']

    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == '__main__':
    print('Generating car sales dataset...')
    dataset_rows = generate_car_sales_dataset(10000)
    save_dataset(dataset_rows, os.path.join('dataset', 'car_sales_dataset.csv'))
    print('Dataset generated and saved to dataset/car_sales_dataset.csv')
