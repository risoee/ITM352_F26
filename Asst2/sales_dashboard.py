
import pandas as pd
import time

# R1
# Lines 9-59 were developed with assistance from ChatGPT.
# Prompt: I pasted the R1 assignment requirements verbatim and asked ChatGPT to help me implement them.
# I reviewed and tested the code to confirm that the data loaded,required columns were validated, and missing values were handled.
def load_data():
    print("\nLoading sales data...")

    start_time = time.time()

    file_url = "https://drive.google.com/uc?export=download&id=1Fv_vhoN4sTrUaozFPfzr0NCyHJLIeXEA"

    try:
        df = pd.read_csv(file_url)

        # Check that all required columns are present.
        required_columns = [
            "order_number", "employee_id", "employee_name",
            "sales_region", "order_date", "order_type",
            "customer_type", "customer_state",
            "product_category", "produce_name",
            "quantity", "unit_price"
        ]

        missing_columns = [
            column for column in required_columns
            if column not in df.columns
        ]

        if missing_columns:
            print("Warning: The following required columns are missing:")
            print(missing_columns)
            return None
        else:
            print("Data validation successful!")

        # Replace missing values with zeros.
        df = df.fillna(0)

        # Check whether the file contains data.
        if df.empty:
            raise ValueError("The sales file contains no data.")

        load_time = time.time() - start_time

        print("\nSales data loaded successfully!")
        print(f"Loading time: {load_time:.2f} seconds")
        print(f"Number of rows: {len(df)}")
        print("\nAvailable columns:")
        print(list(df.columns))

        return df

    except Exception as e:
        print(f"\nError loading sales data: {e}")
        return None
    
# Additional Requirement #7: Input data date range.
# I used ChatGPT to provide a draft of the code for this requirement.
# I reviewed the code and tested it with every analysis option to make sure the selected date range was applied correctly.
def filter_by_date(df):
    """Filter sales records using a date range selected by the user."""

    df = df.copy()
    df["order_date"] = pd.to_datetime(
    df["order_date"], format="mixed", errors="coerce"
)
    earliest = df["order_date"].min()
    latest = df["order_date"].max()

    print("\nAvailable sales date range:")
    print(f"{earliest.date()} to {latest.date()}")

    while True:
        start = input("\nEnter start date (YYYY-MM-DD): ")
        end = input("Enter end date (YYYY-MM-DD): ")

        try:
            start_date = pd.to_datetime(start)
            end_date = pd.to_datetime(end)

            if start_date > end_date:
                print("Start date cannot be after end date.")
                continue

            if start_date < earliest or end_date > latest:
                print("Please enter dates within the available range.")
                continue

            filtered_df = df.loc[
                (df["order_date"] >= start_date) &
                (df["order_date"] < end_date + pd.Timedelta(days=1))
            ].copy()
            # Calculate total sales revenue for each record.
            filtered_df["sales_amount"] = (
                filtered_df["quantity"] * filtered_df["unit_price"]
            )
            if filtered_df.empty:
                print("No sales found. Please try another date range.")
                continue

            print(f"\nRecords found: {len(filtered_df)}")
            return filtered_df

        except (ValueError, TypeError):
            print("Invalid date. Please use YYYY-MM-DD.")

# Additional Requirement #1: Export results to Excel.
# I used ChatGPT to help me implement it then made sure to test it with every option. 
def export_to_excel(result):
    """Ask whether the user wants to save a result as an Excel file."""

    while True:
        choice = input("\nWould you like to export this result to Excel? (yes/no): ").lower()

        if choice in ["yes", "y"]:
            filename = input("Enter filename (without extension): ").strip()

            if not filename:
                print("Filename cannot be empty.")
                continue

            if not filename.endswith(".xlsx"):
                filename += ".xlsx"

            try:
                result.to_excel(filename, index=True)
                print(f"Successfully exported to {filename}")
            except Exception as e:
                print(f"Error exporting file: {e}")

            return

        elif choice in ["no", "n"]:
            print("Export skipped.")
            return

        else:
            print("Please enter yes or no.")

def show_result(result, title):
    """Display an analysis result and offer Excel export."""

    print(f"\n--- {title} ---")

    if isinstance(result.columns, pd.MultiIndex):
        result.columns = [
            " - ".join(str(level) for level in column)
            for column in result.columns
        ]

    print(result.to_string())

    export_to_excel(result)


# R3: Predefined pivot table analyses.
# I used ChatGPT to help draft the code for the eight analytical tasks using Pandas pivot tables. I provided the assignment instructions
# and asked for help implementing each analysis.
# I reviewed and tested each option, making adjustments to the grouping and formatting when needed to make the results easier to read.
def analysis_1(df):
    """Display the first n rows of the sales data."""
    while True:
        number = input(
            f"How many rows would you like to display? (1-{len(df)}): "
        )
        try:
            number = int(number)

            if 1 <= number <= len(df):
                result = df.head(number)

                print("\n--- First Rows of Sales Data ---")
                print(result.to_string(index=False))

                export_to_excel(result)
                return

            print("Please enter a number within the available range.")

        except ValueError:
            print("Please enter a valid whole number.")


def analysis_2(df):
    result = pd.pivot_table(
        df, index="sales_region", columns="order_type",
        values="sales_amount", aggfunc="sum", fill_value=0
    )
    show_result(result, "Total Sales by Region and Order Type")

def analysis_3(df):
    result = pd.pivot_table(
        df,
        index=["sales_region", "customer_state"],
        columns="order_type",
        values="sales_amount",
        aggfunc="mean",
        fill_value=0
    )
    show_result(result, "Average Sales by Region, State and Order Type")

def analysis_4(df):
    result = pd.pivot_table(
        df,
        index=["customer_type", "order_type", "customer_state"],
        values="sales_amount",
        aggfunc="sum",
        fill_value=0
    )
    show_result(result, "Sales by Customer Type and Order Type by State")

def analysis_5(df):
    result = pd.pivot_table(
        df, index=["sales_region", "produce_name"],
        values=["quantity", "unit_price"],
        aggfunc="sum", fill_value=0
    )
    show_result(result, "Sales Quantity and Price by Region and Product")

def analysis_6(df):
    result = pd.pivot_table(
        df, index=["order_type", "customer_type"],
        values=["quantity", "unit_price"],
        aggfunc="sum", fill_value=0
    )
    show_result(result, "Sales Quantity and Price by Customer and Order Type")

def analysis_7(df):
    result = pd.pivot_table(
        df, index="product_category",
        values="unit_price", aggfunc=["max", "min"], fill_value=0
    )
    show_result(result, "Maximum and Minimum Sales Price by Category")

def analysis_8(df):
    result = pd.pivot_table(
        df, index="sales_region",
        values="employee_name", aggfunc=pd.Series.nunique,
        fill_value=0
    )
    show_result(result, "Unique Employees by Region")

# R4: Custom pivot table.
# I used ChatGPT to help draft the code that allows users to create their own pivot tables by selecting row fields, column fields, value fields, and calculation methods.
# I reviewed the code and tested different field selections and calculations to make sure the custom pivot table worked correctly.
def custom_pivot(df):
    """Allow the user to create a custom pivot table."""

    row_options = [
        "sales_region", "order_type", "customer_type",
        "customer_state", "product_category",
        "produce_name", "employee_name"
    ]

    value_options = ["quantity", "unit_price", "sales_amount"]
    agg_options = ["sum", "mean", "count", "max", "min"]

    print("\nAvailable row fields:")
    for field in row_options:
        print("-", field)

    row_field = input("\nChoose a row field: ").strip()

    if row_field not in row_options:
        print("Invalid row field.")
        return

    column_field = input(
        "Choose a column field (or press Enter to skip): "
    ).strip()

    if column_field and column_field not in row_options:
        print("Invalid column field.")
        return

    print("\nAvailable value fields:")
    for field in value_options:
        print("-", field)

    value_field = input("\nChoose a value field: ").strip()

    if value_field not in value_options:
        print("Invalid value field.")
        return

    print("\nAvailable calculations:")
    for method in agg_options:
        print("-", method)

    agg_method = input("\nChoose a calculation: ").strip().lower()

    if agg_method not in agg_options:
        print("Invalid calculation.")
        return

    pivot_settings = {
        "data": df,
        "index": row_field,
        "values": value_field,
        "aggfunc": agg_method,
        "fill_value": 0
    }

    if column_field:
        pivot_settings["columns"] = column_field

    result = pd.pivot_table(**pivot_settings)

    show_result(result, "Custom Pivot Table")

# R2: Main menu.
# I used ChatGPT to help organize the menu structure and determine how to display the available options to users.
# I reviewed the suggested code and tested the menu to make sure users could navigate between the different analyses and exit
# the program correctly.

menu_items = (
    ("Display first n rows", analysis_1),
    ("Total sales by region and order type", analysis_2),
    ("Average sales by region, state and order type", analysis_3),
    ("Sales by customer type and order type by state", analysis_4),
    ("Sales quantity and price by region and product", analysis_5),
    ("Sales quantity and price by customer and order type", analysis_6),
    ("Maximum and minimum sales price by category", analysis_7),
    ("Unique employees by region", analysis_8),
    ("Custom pivot table", None),
    ("Exit", None)
)

def main():
    sales_data = load_data()

    if sales_data is None:
        return

    while True:
        print("\n========== SALES DASHBOARD ==========")

        for number, item in enumerate(menu_items, start=1):
            print(f"{number}. {item[0]}")

        choice = input("\nSelect an option (1-10): ")

        if not choice.isdigit() or not 1 <= int(choice) <= 10:
            print("Invalid choice. Please select 1-10.")
            continue

        choice = int(choice)

        if choice == 10:
            print("Exiting Sales Dashboard. Goodbye!")
            break

        if choice == 1:
            filtered_data = filter_by_date(sales_data)
            analysis_1(filtered_data)

        elif choice == 9:
            filtered_sales = filter_by_date(sales_data)
            custom_pivot(filtered_sales)
        else:
            filtered_sales = filter_by_date(sales_data)
            menu_items[choice - 1][1](filtered_sales)


# Main Program
if __name__ == "__main__":
    main()