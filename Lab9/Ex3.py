# Read taxi_1000.csv and calculate the total of all faresm average fare,
# and max trip distance
import csv 

filename = "../taxi_1000.csv"

with open(filename, "r", newline="") as file:
    csv_reader = csv.DictReader(file)

    total_fares = 0.0
    max_distance = 0.0
    average_fare = 0.0
    num_rows = 0

    for row in csv_reader:
        if num_rows == 0:
            # Skip the header row
            fare_index = row.index ('fare') #Get the index of the fare column
            distance_index = row.index('trip_miles') #Get the index of the distance column
            num_rows += 1
            continue

        if (num_rows > 0):
            fare = float(row['fare_index'])
            distance = float(row['distance_index'])

            total_fares += fare
            if distance > max_distance:
                max_distance = distance

            num_rows += 1

if num_rows > 1:
    average_fare = total_fares / (num_rows - 1)  # Subtract 1 for the header row

print(f"Total fares: ${total_fares:.2f}")
print(f"Average fare: ${average_fare:.2f}")
print(f"Max trip distance: {max_distance:.2f} miles")