# Ejemplo de generación de datos
from faker import Faker
from typing import Tuple
import random
fake = Faker()
from utils import get_customer_ids, get_product_data

def generate_customers(no_clients: int) -> Tuple[list, list]:
    customers = []
    columns = ['first_name', 'last_name', 'email', 'city', 'state', 'registration_date', 'status']
    for _ in range(no_clients):
        customers.append((
            fake.first_name(),
            fake.last_name(),
            fake.email(),
            fake.city(),
            fake.state(),
            fake.date_between(start_date='-2y'),
            fake.random_element(['active', 'inactive'])
        ))
    return customers, columns

def generate_products(no_products: int) -> Tuple[list, list]:
    category_products = {
        'Electronics': [
            'iPhone 15', 'Samsung Galaxy S24', 'MacBook Pro', 'Dell XPS 13',
            'iPad Air', 'Sony WH-1000XM5', 'AirPods Pro', 'Nintendo Switch',
            'PlayStation 5', 'Xbox Series X', 'Apple Watch', 'Fitbit Versa',
            'Canon EOS R5', 'GoPro Hero 12', 'Tesla Model Y', 'Ring Doorbell'
        ],
        'Books': [
            'The Great Gatsby', 'To Kill a Mockingbird', '1984', 'Pride and Prejudice',
            'The Catcher in the Rye', 'Lord of the Rings', 'Harry Potter Series',
            'The Da Vinci Code', 'Gone Girl', 'The Hunger Games', 'Twilight',
            'Fifty Shades of Grey', 'The Alchemist', 'Life of Pi'
        ],
        'Food': [
            'Coca-Cola', 'Pepsi', 'Red Bull', 'Monster Energy', 'Starbucks Coffee',
            'Lay\'s Chips', 'Oreo Cookies', 'Nutella', 'Pringles', 'KitKat',
            'Snickers', 'M&Ms', 'Doritos', 'Cheetos', 'Gatorade', 'Sprite'
        ],
        'Sports': [
            'Nike Air Max', 'Adidas Ultraboost', 'Wilson Tennis Racket',
            'Spalding Basketball', 'Yeti Cooler', 'Peloton Bike', 'Bowflex Dumbbells',
            'TRX Suspension Trainer', 'Fitbit Charge', 'Garmin Watch',
            'Coleman Tent', 'Patagonia Backpack', 'Hydro Flask Water Bottle'
        ]
    }
    price_range = {
            'Electronics': (1500000, 2000000),
            'Books': (80000, 150000),
            'Food': (20000, 30000),
            'Sports': (100000, 200000)
        }
    columns = ['product_name', 'category', 'price', 'stock_quantity']
    products = []
    
    for _ in range(no_products):
        category = random.choice(list(category_products.keys()))
        product_name = random.choice(category_products[category])
        products.append((
            product_name,  # product_name
            category,  # category
            round(random.uniform(price_range[category][0], price_range[category][1]), 2),  # price
            random.randint(0, 100)  # stock_quantity
        ))
    return products, columns

def generate_orders(no_orders: int) -> Tuple[list, list]:
    orders = []
    order_details = []
    customer_ids = get_customer_ids()
    product_data = get_product_data()
    #print(product_data)
    for i in range(no_orders):
        customer_id = random.choice(customer_ids)[0]
        orders.append((
            customer_id,
            fake.date_between(start_date='-2y'),
            random.choice(['pending', 'shipped', 'delivered', 'cancelled'])
        ))
        selected_product = random.choice(product_data)
        order_details.append((
            selected_product[0],
            i,
            random.randint(1, 20),
            selected_product[1]
        ))
    return orders, order_details

generate_orders(100)