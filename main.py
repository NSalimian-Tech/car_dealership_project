from car import Car
from database import (initialize_database, import_cars, add_car, get_all_cars,
                      get_car_by_id, update_car, delete_car, search_cars)

def show_menu():
    print("\n" + "="*40)
    print("   🚗  CAR DEALERSHIP MANAGER")
    print("="*40)
    print("1. Add New Car")
    print("2. View All Cars")
    print("3. Update Car Details")
    print("4. Delete Car")
    print("5. Search Car")
    print("6. Exit")
    return input("\nChoose an option(1-6): ")


def add_car_flow():
    print("\n--- Add a New Vehicle ---")
    try:
        make = input("Make: ")
        model = input("Model: ")
        year = int(input("Year: "))
        price = float(input("Price: "))
        mileage = int(input("Mileage: "))
        
        new_car = Car(make, model, year, price, mileage)
        add_car(new_car)   
        print(f" Success! Car added with ID: {new_car.id}")
    except ValueError:
        print(" Error: Please enter numbers for Year, Price, and Mileage.")

def view_all_cars_flow():
    print("\n--- Current Cars ---")
    cars = get_all_cars()
    if not cars:
        print("Empty. No cars found in database.")
    else:
        for car in cars:
            print(car)

def delete_car_flow():
    print("\n--- Delete a Vehicle ---")
    try:
        car_id = int(input("Enter the ID of the car to delete: "))
        car = get_car_by_id(car_id) 
        
        if car:
            print(f"Target: {car}")
            confirm = input("Are you sure you want to delete this car? (y/n): ").lower()
            if confirm == 'y':
                if delete_car(car_id):
                    print(" Car deleted successfully!")
            else:
                print(" Deletion cancelled.")
        else:
            print(f" No car found with ID: {car_id}")
    except ValueError:
        print(" Error: ID must be a number.")


def search_cars_flow ():
    print("\n--- Search Cars ---")
    keyword = input("Enter search term (Make, Model, or Year): ")
    results = search_cars(keyword)
    if results:
        print(f"\nFound {len(results)} matching car(s):")
        for car in results:
            print(car)
    else:
        print(f" No cars found matching '{keyword}'")


def update_car_flow():
    print("\n--- Update Car Details ---")
    try:
        car_id = int(input("Enter the ID of the car to update: "))
        car = get_car_by_id(car_id)
        
        if not car:
            print(f" No car found with ID: {car_id}")
            return

        print(f"Current details: {car}")
        print("Enter new values (or press Enter to keep current):")
        
        new_make = input(f"Make [{car.make}]: ") or car.make
        new_model = input(f"Model [{car.model}]: ") or car.model
        
        year_input = input(f"Year [{car.year}]: ")
        new_year = int(year_input) if year_input else car.year
        
        price_input = input(f"Price [{car.price}]: ")
        new_price = float(price_input) if price_input else car.price
        
        car.make, car.model, car.year, car.price = new_make, new_model, new_year, new_price
        
        update_car(car)
        print(" Car updated successfully!")
        
    except ValueError:
        print(" Error: Invalid number format.")


def main():
    initialize_database()
    import_cars() 
    
    while True:
        choice = show_menu()
        
        if choice == "1":
            add_car_flow()
        elif choice == "2":
            view_all_cars_flow()
        elif choice == "3":
            update_car_flow() 
        elif choice == "4":
            delete_car_flow() 
        elif choice == "5":
            search_cars_flow()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()


    