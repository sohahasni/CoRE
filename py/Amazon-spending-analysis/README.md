# Amazon-Spending-Analyzer

A Python-based web application built using Streamlit that helps users analyze their Amazon purchase history and understand their spending habits through data analysis and visualizations.

## Project Overview

The Amazon Spending Analyzer allows users to upload their Amazon order history in CSV format and explore their spending patterns.
The application processes the uploaded data, cleans price-related columns, calculates spending metrics, and generates visualizations to provide insights into purchasing behavior.

Features
CSV File Upload: Upload Amazon order history in CSV format.
Data Cleaning: Removes currency symbols, commas, and handles invalid numerical values.
Spending Summary: Calculates total spending, average shipment value, product costs, discounts, and shipping charges.
Product-wise Analysis: Identifies the top 10 products based on spending.
Category-wise Analysis: Groups products into categories based on product names and visualizes spending.
Data Preview: Displays uploaded dataset information and sample records.
Cleaned CSV Download: Allows users to download the processed dataset.

# Technologies Used:

Python
Pandas
Streamlit
Matplotlib

## Installation and Setup
1. Clone the repository
bash
git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the project folder
bash
cd Amazon-Spending-Analyzer

3. Install dependencies
bash
pip install -r requirements.txt

4. Run the Streamlit application
bash
streamlit run app.py


The application will open in your browser.

# How to Use:
Download your Amazon order-related data.
Prepare the data in CSV format.
Open the Amazon Spending Analyzer application.
Upload your CSV file.
View the spending summary and visualizations.
Explore product-wise and category-wise spending.
Download the cleaned dataset if required.

## Project Insights

The application helps users understand:
How much they spend on Amazon.
Their average shipment value.
How much they save through discounts.
Their product-wise spending patterns.
Which product categories account for the highest spending.

## Future Improvements
Monthly and yearly spending analysis.
Interactive charts and dashboards.
Improved automatic product categorization.
Refund and cancellation analysis.
Spending trends and purchase behavior insights.
Support for different Amazon order export formats.
## ⚠️ Important Notes
The application expects CSV files containing the required order and price columns.
Column names may differ depending on the Amazon export format.
Product categorization is based on predefined keywords and may require manual improvements.
Spending calculations should account for duplicate shipment records, cancellations, and refunds.
Do not upload personal Amazon order history or sensitive customer information to a public GitHub repository.

⭐ If you find this project interesting, feel free to star the repository!
