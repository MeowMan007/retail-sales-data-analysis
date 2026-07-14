import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_raw_dataset(filename="retail_sales_dataset.csv", num_records=52000):
    np.random.seed(42)
    random.seed(42)
    
    categories = ['Electronics', 'Clothing', 'Home & Kitchen', 'Books', 'Sports']
    genders = ['Male', 'Female', 'Non-Binary']
    regions = ['North', 'South', 'East', 'West']
    payments = ['Credit Card', 'PayPal', 'Cash', 'Debit Card']
    
    # Store price distributions per category
