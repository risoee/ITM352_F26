
import csv

total_fares = 0
count = 0
max_trip_miles = 0

with open("taxi_1000.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        fare = float(row["Fare"])
        miles = float(row["Trip Miles"])

        if fare > 10:
            total_fares += fare
            count += 1

            if miles > max_trip_miles:
                max_trip_miles = miles

average_fare = total_fares / count if count > 0 else 0

print("Total fares over $10: $", round(total_fares, 2))
print("Average fare over $10: $", round(average_fare, 2))
print("Maximum trip distance:", max_trip_miles, "miles")