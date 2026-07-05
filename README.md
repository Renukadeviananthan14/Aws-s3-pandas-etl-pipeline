# 🚀 AWS S3 + Python Pandas ETL Pipeline

## 📌 Project Overview
This project demonstrates an end-to-end ETL pipeline using AWS S3 and Python Pandas.  
Raw sales data is extracted from S3, cleaned and transformed using Pandas, and analyzed to generate business insights.

---

## 🏗️ Architecture
S3 (Raw Data) → Python Pandas (ETL) → Processed Data → S3

---

## 🛠️ Tech Stack
- AWS S3
- Python
- Pandas
- Boto3

---

## 🔄 ETL Process
- Extract data from AWS S3
- Clean data (duplicates, null handling)
- Feature engineering (total revenue calculation)
- Business analysis using groupby
- Export processed data back to S3

---

## 📊 Key Insights Generated
- City-wise revenue analysis
- Product performance ranking
- Category-wise revenue
- Payment mode analysis
- Top-selling products

---

## 🚀 How to Run
1. Configure AWS credentials
2. Install requirements:
   pip install -r requirements.txt
3. Run notebook or script

---

## 📌 Author
Built as part of a cloud data engineering learning project.
