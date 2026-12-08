import numpy as np
sales=np.array([
    [120,130,140,150,160],
    [141,152,153,163,110],
    [132,156,176,186,196]
])
print(sales)
products=np.array(["laptop","mouse","mobile","headphones","calculator"])
total_sales=sales.sum(axis=0)
print("total sales per product",total_sales)
# avg sales per day
daily_avg=sales.mean(axis=1)
print("daily avg is",daily_avg)
# best saling product
print("best sealing product = " ,products[np.argmax(total_sales)])
