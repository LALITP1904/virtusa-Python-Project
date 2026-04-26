rates = {
    "economy": 10,
    "premium": 18,
    "suv": 25
}
def is_peak(start, end):
    return not (end < 17 or start > 20)
def calculate_fare(km, vehicle_type, start_hour, end_hour):
    if vehicle_type not in rates:
        return "Service Not Available"
    base_price = km * rates[vehicle_type]
    if is_peak(start_hour, end_hour):
        return base_price * 1.5
    return base_price
try:
    distance = float(input("Enter distance (in km): "))
    vehicle_type = input("Enter vehicle type (Economy / Premium / SUV): ").lower()
    start_time = int(input("Enter START hour (0-23): "))
    end_time = int(input("Enter END hour (0-23): "))
    if not (0 <= start_time <= 23 and 0 <= end_time <= 23):
        print("Invalid hour! Enter between 0 and 23.")
        exit()
    if start_time > end_time:
        print("Start time cannot be greater than end time.")
        exit()
    result = calculate_fare(distance, vehicle_type, start_time, end_time)
    print("\n----- Ride Receipt -----")
    if result == "Service Not Available":
        print(result)
    else:
        print(f"Distance: {distance} km")
        print(f"Vehicle Type: {vehicle_type}")
        print(f"Ride Time: {start_time} to {end_time}")
        if is_peak(start_time, end_time):
            print("Surge Applied: Yes (1.5x)")
        else:
            print("Surge Applied: No")
        print(f"Total Fare: ₹ {result:.2f}")
    print("----------------------------")
except ValueError:
    print("Invalid input! Please enter correct values.")