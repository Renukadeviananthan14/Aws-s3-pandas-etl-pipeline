import boto3
import pandas as pd

# S3 connection
s3 = boto3.client('s3')

bucket = "your-bucket-name"
file_key = "raw/sales_data.csv"

# Extract
obj = s3.get_object(Bucket=bucket, Key=file_key)
df = pd.read_csv(obj['Body'])

# Transform
df = df.drop_duplicates()
df['payment_mode'] = df['payment_mode'].fillna('UNKNOWN')
df = df[df['order_status'] == 'Completed']
df['total_amount'] = df['quantity'] * df['price']

# Analysis
print("Total Revenue:", df['total_amount'].sum())

print(df.groupby('city')['total_amount'].sum().sort_values(ascending=False))

# Load
df.to_csv("cleaned_sales_data.csv", index=False)

s3.upload_file(
    "cleaned_sales_data.csv",
    bucket,
    "processed/cleaned_sales_data.csv"
)

print("Pipeline completed successfully 🚀")
