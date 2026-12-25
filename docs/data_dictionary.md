# Data Dictionary — Olist (9 tables)
Source: Kaggle Brazilian E-Commerce Public Dataset by Olist, CC BY-NC-SA 4.0. Real anonymised orders 2016-2018. Raw data NOT redistributed; download from Kaggle into data/raw/.
orders (99,441): order_id, customer_id, status, purchase/approval/delivery/estimated timestamps.
order_items (112,650): order_id, product_id, seller_id, price, freight_value.
payments: payment_type, installments, payment_value. reviews: review_score 1-5, comments.
customers: customer_id (per order) vs customer_unique_id (true person), state/city.
products: category (Portuguese), dimensions. sellers: seller state/city. geolocation: zip lat/lng. translation: category EN.
Limitations: 2016-18 Brazil only, anonymised, sparse repeat purchases, review text PT, no cost/margin/marketing data, delivered-only revenue definition.
