
class Bike:
    def __init__(self, bike_number, model, rent_per_day, category):
        self.bike_number = bike_number
        self.model = model
        self.rent_per_day = rent_per_day
        self.category = category
        self.available = True

    def display(self):
        print("Bike Number:", self.bike_number)
        print("Model:", self.model)
        print("Rent Per Day: Rs.", self.rent_per_day)
        print("Category:", self.category)
        print("------------------------")


class RentalAgency:
    def __init__(self):
        self.bikes = []

    def add_bike(self, bike):
        self.bikes.append(bike)
        print("Bike added successfully!")

    def display_available_bikes(self):
        print("\nAvailable Bikes")
        print("========================")

        found = False

        for bike in self.bikes:
            if bike.available:
                bike.display()
                found = True

        if not found:
            print("No bikes available.")


# Main Program
agency = RentalAgency()

while True:
    print("\n===== BIKE RENTAL MANAGEMENT =====")
    print("1. Add Bike")
    print("2. Display Available Bikes")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        number = input("Enter Bike Number: ")
        model = input("Enter Bike Model: ")
        rent = float(input("Enter Rent Per Day: "))

        print("Select Category:")
        print("1. Premium")
        print("2. Standard")
        print("3. Economy")

        cat_choice = int(input("Enter category choice: "))

        if cat_choice == 1:
            category = "Premium"
        elif cat_choice == 2:
            category = "Standard"
        elif cat_choice == 3:
            category = "Economy"
        else:
            print("Invalid category!")
            continue

        bike = Bike(number, model, rent, category)
        agency.add_bike(bike)

    elif choice == 2:
        agency.display_available_bikes()

    elif choice == 3:
        print("Thank you for using Bike Rental System!")
        break

    else:
        print("Invalid choice!")
