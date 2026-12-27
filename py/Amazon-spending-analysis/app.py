import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("How much have you spent on Amazon?")
st.write('This app will help you analyze your Amazon orders and visualize your spending habits.')
st.write('To get started, please download your Amazon order history as a CSV file and upload it below.')
st.write(' You can download your Amazon order history by logging into your Amazon account, navigating to Your Account → Request Your Data, and requesting your order-related information. ' \
'Once Amazon makes your data available, download the archive and upload the relevant file here..')

orders = st.file_uploader(
    "Upload a File:",
    type=["csv"]
)

if orders is not None:

    # Read CSV
    df = pd.read_csv(orders)
    product_name= df["Product Name"].astype(str).str.lower()

    def categorize_product(product_name):
        product_name = str(product_name).lower()

        if any(word in product_name for word in [
            "laptop", "computer", "keyboard", "mouse", "monitor"
        ]):
            return "Computers"

        elif any(word in product_name for word in [
            "phone", "mobile", "headphone", "earphone",
            "speaker", "charger", "samsung", "Havells", "boat", "mi", "realme", "oppo", "vivo", "Digital", "tv", "television", "camera", "dslr"
        ]):
            return "Electronics"

        elif any(word in product_name for word in [
            "shirt", "shoes", "jeans", "dress",
            "watch", "jacket"
        ]):
            return "Fashion"

        elif any(word in product_name for word in [
            "pan", "cooker", "bottle", "furniture",
            "sofa", "bedsheet"
        ]):
            return "Home & Kitchen"

        elif any(word in product_name for word in [
            "cream", "shampoo", "perfume", "soap",
            "face wash"
        ]):
            return "Beauty & Personal Care"
        elif any(word in product_name for word in [
            "grocery" , "snack", "dishwash" "beverage", "Coconut" ,"tea", "coffee" , "oil", "cake", "chocolate","choco", "sugar", "salt", "rice", "flour"]):
            return "Grocery"
        elif any(word in product_name for word in [
            "book", "novel", "magazine", "comic", "study material"
        ]):
            return "Books"
        elif any(word in product_name for word in [
            "Amazon Pay Wallet", "gift card", "voucher" , "Credit Card"
        ]):
            return "Gift Cards, Vouchers & Subscriptions"
       


        else:
            return "Others"

    if "Product Name" in df.columns:
        df["Category"] = df["Product Name"].apply(categorize_product)

    st.write(df.head())

    # Cleaning

    price_columns = ["Shipment Item Subtotal", "Shipment Item Subtotal Tax", "Total Amount", "Shipping Charge", "Total Discounts", "Unit Price", "Unit Price Tax"]

    for col in price_columns:
     df[col] = (
        df[col]
        .astype(str)
        .str.replace("Not Available", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )

     df[col] = pd.to_numeric(df[col], errors="coerce")
    # Metrics
    st.subheader("Spending Summary")
    
    total_spent = df["Total Amount"].sum()
    average_order = df["Total Amount"].mean()
    total_actual_cost = df["Shipment Item Subtotal"].sum()
    
    col1, col2, col3 = st.columns(3)
    
    col1.metric(
                "Total Spent",
                f"₹{total_spent:,.2f}"
            )
    
    col2.metric(
                "Average Product Price",
                f"₹{average_order:,.2f}"
            )
    
    col3.metric(
                "Total Actual Value",
                f"₹{total_actual_cost:,.2f}"
            )
    col4, col5, col6 = st.columns(3)
    col4.metric(
                "Total Savings",
                f"₹{df['Total Discounts'].sum():,.2f}"
            )
    col5.metric(
                "Total Shipping Charges",
                f"₹{df['Shipping Charge'].sum():,.2f}"
            )
    col6.metric(
                "Total Cost Paid after Discounts",
                f"₹{df['Shipment Item Subtotal'].sum():,.2f}"
            )
    # PRODUCT-WISE SPENDING
    st.subheader("Product-wise Spending")
    
    product_spending = (
                df.groupby("Order ID")["Shipment Item Subtotal"]
                .sum()
                .sort_values(ascending=False)
                .head(10)
            )
    
    fig, ax = plt.subplots(figsize=(12, 5))
    
    product_spending.plot(
                kind="bar",
                ax=ax,
                color="skyblue"
            )
    
    ax.set_xlabel("Order ID")
    
    ax.set_ylabel("Discounted Price (₹)")
    
    ax.set_title("Top 10 Orders by Discounted Price")
    
    plt.xticks(rotation=45)
    
    plt.tight_layout()
    
    st.pyplot(fig)
    
    # CATEGORY-WISE ANALYSIS
            
    if "Category" in df.columns:
    
                st.subheader("Category-wise Analysis")
    
                category_spending = (
                    df.groupby("Category")["Shipment Item Subtotal"]
                    .sum()
                    .sort_values(ascending=False)
                    .head(10)
                )
    
                fig2, ax2 = plt.subplots(figsize=(10, 5))
    
                category_spending.plot(
                    kind="bar",
                    ax=ax2,
                    color="pink"
                )
    
                ax2.set_xlabel("Category")
    
                ax2.set_ylabel("Discounted Price (₹)")
    
                ax2.set_title("Category-wise Spending")
    
                plt.xticks(rotation=45)
    
                plt.tight_layout()
    
                st.pyplot(fig2)
    
    # DOWNLOAD CLEANED DATA
  
    st.subheader("Download Cleaned Dataset")
    
    csv = df.to_csv(index=False).encode("utf-8")
    
    st.download_button(
                label="Download Cleaned CSV",
                data=csv,
                file_name="cleaned_amazon_data.csv",
                mime="text/csv"
            )

    
else:
    st.warning("Please upload a CSV file to continue.")
    
