from pathlib import Path

import pandas as pd


def display_initial_rows(data):
	"""Prompt for and display a requested number of initial DataFrame rows."""
	while True:
		response = input("How many initial rows would you like to see? ").strip()

		try:
			row_count = int(response)
			if row_count < 0:
				print("Please enter a non-negative whole number.")
				continue
		except ValueError:
			print("Invalid entry. Please enter a whole number, such as 5.")
			continue

		print(data.head(row_count))
		return


def show_employees_by_region(data):
	"""Display the number of unique employees assigned to each region."""
	required_columns = {"sales_region", "employee_id"}
	if not required_columns.issubset(data.columns):
		print("The sales data must contain sales_region and employee_id columns.")
		return

	employee_counts = (
		data.groupby("sales_region")["employee_id"].nunique().sort_index()
	)
	print(employee_counts.to_string())


def exit_program(_data=None):
	"""Display a goodbye message and signal the main loop to stop."""
	print("Exiting the program. Goodbye!")
	return False


menu_options = (
	("Show the first n rows of sales data", display_initial_rows),
	("Show the number of employees by region", show_employees_by_region),
	("Exit the program", exit_program),
)


def display_menu():
	"""Display available actions and return the user's menu entry."""
	print("\nSales Data Menu")
	for index, (description, _) in enumerate(menu_options, start=1):
		print(f"{index}. {description}")
	return input("Select an option: ").strip()


def main():
	"""Load sales data and repeatedly process menu selections."""
	csv_file = Path(__file__).resolve().parent.parent / "sales_data.csv"
	try:
		sales_data = pd.read_csv(csv_file)
	except (OSError, pd.errors.ParserError) as error:
		print(f"Unable to load sales data from {csv_file}: {error}")
		return

	while True:
		selection = display_menu()
		try:
			option_number = int(selection)
		except ValueError:
			option_number = 0

		if not 1 <= option_number <= len(menu_options):
			print(f"Invalid selection. Enter a number from 1 to {len(menu_options)}.")
			continue

		action = menu_options[option_number - 1][1]
		if action(sales_data) is False:
			break


if __name__ == "__main__":
	main()
