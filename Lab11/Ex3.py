# Create a dataframe from a CSV file and create a pivot table to aggregate sales by region and order type
# Name: Rin Isoe 
# Date: Oct 30, 2026

import pandas as pd
import numpy as np
import ssl

# Ignore SSL certificate erros 
ssl._create_default_https_context = ssl._create_unverified_context
# Tell Pamdas to print all colums when displaying a DataFrame
pd.set_option('display.max_columns', None)
pd.set_option('display.float_format', '{:.2f}'.format)

csv_file = 'https://drive.google.com/uc?id=1ujY0WCcePdotG2xdbLyeECFW9lCJ4t-K&export=download'

try:
    df = pd.read_csv(csv_file, engine='python', on_bad_lines='skip')
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce', format ='%Y-%m-%d')
    print(df.head())

    # Calculate sales total per row 
    df['sales'] = df['quantity'] * df['unit_price']

    # Create a pivot table aggregating sales by region and order type 
    pivot_table = pd.pivot_table(df, 
                                 values='sales',
                                 index=['customer_state'],
                                 columns=['customer_type', 'order_type'],
                                 aggfunc=np.mean,
                                 margins=True,
                                 margins_name='Total Sales',)
    print(pivot_table)

except Exception as e:
    print("Error occured while reading the CSV file:", e)