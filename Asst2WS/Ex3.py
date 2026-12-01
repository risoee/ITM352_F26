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
