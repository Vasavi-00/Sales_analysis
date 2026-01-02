import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Root@12345",
    database="SalesDB"
)

queries = {
    "Total Sales per Region": """
        SELECT Region, SUM(Sales_Amount) AS Total_Sales
        FROM sales_data
        GROUP BY Region;
    """,
    "Top 5 Products by Sales": """
        SELECT Product_ID, SUM(Sales_Amount) AS Total_Sales
        FROM sales_data
        GROUP BY Product_ID
        ORDER BY Total_Sales DESC
        LIMIT 5;
    """,
    "Average Discount by Customer Type": """
        SELECT Customer_Type, AVG(Discount) AS Avg_Discount
        FROM sales_data
        GROUP BY Customer_Type;
    """,
    "Monthly Sales Trend": """
        SELECT DATE_FORMAT(Sale_Date, '%Y-%m') AS Sale_Month, SUM(Sales_Amount) AS Monthly_Sales
        FROM sales_data
        GROUP BY Sale_Month
        ORDER BY Sale_Month;
    """,
    "Sales by Sales Rep in Each Region": """
        SELECT Region, Sales_Rep, SUM(Sales_Amount) AS Total_Sales
        FROM sales_data
        GROUP BY Region, Sales_Rep
        ORDER BY Region, Total_Sales DESC;
    """
}

for title, query in queries.items():
    df = pd.read_sql(query, conn)
    print(f"\n--- {title} ---")
    print(df.head())

    plt.figure(figsize=(8,5))
    # your plotting code
    plt.savefig(f"{title}.png")  # save plot
    plt.close()                  # close figure to continue

    # Visualization
    plt.figure(figsize=(8,5))
    if title == "Monthly Sales Trend":
        plt.plot(df.iloc[:,0], df.iloc[:,1], marker='o')
        plt.xticks(rotation=45)
    elif title == "Sales by Sales Rep in Each Region":
        for region in df['Region'].unique():
            region_df = df[df['Region']==region]
            plt.bar(region_df['Sales_Rep'], region_df['Total_Sales'], label=region)
        plt.xticks(rotation=45)
        plt.legend()
    else:
        plt.bar(df.iloc[:,0], df.iloc[:,1])
        plt.xticks(rotation=45)
    
    plt.title(title)
    plt.ylabel(df.columns[1])
    plt.tight_layout()
    plt.show()

