print("=== WELCOME TO AUTOPARK!===")
current_user = None
client_name = []
car_model = []
car_plate = []
car_color = []
car_age = []
daily_rate = []
balance = []
clients_list = []
remove_name = []
hourly_rate = 10.00
park_spots = 100
logged_in = False

while True:
    print("\n1 - New Client:")
    print("2 - Client")
    print("3 - Check-in")
    print("4 - Check-out")
    print("5 - Account statement")
    print("6 - Payment")
    print("7 - Delete Client")
    print("8 - Parking Spots")
    print("0 - Exit")
    option = input("Choose an option: ")


    if option == "1":
        if len(clients_list) >= park_spots:
            print("Error!No spots Available Now")
        else:
            name = input("Enter the new Client's Name: ")
            model_car = input("Enter the Car Model: ")
            plate_car = input("Enter the Car Plate: ")
            while plate_car in car_plate:
                print("Existing Client!")
                plate_car = input("Enter the Car Plate: ")    
            color_car = input("Enter the Car Color: ")
            age_car = input("Enter Car Age: ")
            daily_hours = float(input("Enter the duration of the car's stay: "))
            while daily_hours <= 0:
                print("Error! Enter a valid period.")
                daily_hours = float(input("Enter the duration of the car's stay: "))
            balance.append(0.0)
        

            client_name.append(name)
            car_model.append(model_car)
            car_plate.append(plate_car)
            car_color.append(color_car)
            car_age.append(age_car)
            daily_rate.append(daily_hours)
            clients_list.append(plate_car)

            print("Registration completed successfully!")

    elif option in ["3", "4", "5", "6", "7"] and not logged_in:
        print("Please enter a registered plate in Option 2 first!")
    
    elif option == "2":
        plate_car = input("Enter Car Plate: ")
        if plate_car in car_plate:
            indice = car_plate.index(plate_car)
            logged_in = True
            current_user = indice
            print(f"Welcome! {client_name[indice]}")
        else:
            print("Client not Found!")

    elif option == "3":
        if logged_in == True:
            checkin_time = float(input("Enter the duration of the car's stay: "))
            while checkin_time <= 0:
                print("Error! Enter a valid period.")
                checkin_time = float(input("Enter the duration of the car's stay: "))
            
            daily_rate[current_user] = checkin_time
            print(f"Cliente: {client_name[current_user]}, Car Plate:  {car_plate[current_user]} e Time: {daily_rate[current_user]}")

    elif option == "4":
        balance[current_user] = hourly_rate * daily_rate[current_user]
        print(f"Amount owed by the client: {balance[current_user]:.2f}")

    elif option == "5":
          print(f"Amount owed by the client:{client_name[current_user]}, {car_model[current_user]}, {car_plate[current_user]}, {daily_rate[current_user]}, {hourly_rate}, {balance[current_user]:.2f}")

    
    elif option == "6":
        if balance[current_user] <= 0:
            print(f"The client: {client_name[current_user]} has no outstanding balance:{balance[current_user]}.")

        else:
            payment = float(input(f"Enter the amount to be paid: "))
            while payment <= 0:
                print(f"Error!Enter a valid value.")
                payment = float(input(f"Enter the amount to be paid: "))

            total_account = payment - balance[current_user]
                    
            if payment < balance[current_user]:
                total_account = balance[current_user] - payment
                balance[current_user] = total_account
                print(f"Partial amount paid {payment:.2f}, Remaining amount{total_account:.2f}")

            else:
                total_account = payment - balance[current_user]
                balance[current_user] = 0.0
                print(f"Change:{total_account:.2f}")

    elif option == "7":
        delete_client = input(f"Do you want to delete the client? Y or N{client_name[current_user]}: ").strip().lower()
        if delete_client in ["yes" , "y" , "Yes" , "YES" , "Y"]:
            remove_name.append(client_name[current_user])
            client_name.pop(current_user)
            car_model.pop(current_user)
            car_plate.pop(current_user)
            car_age.pop(current_user)
            daily_rate.pop(current_user)
            car_color.pop(current_user)
            balance.pop(current_user)
            clients_list.pop(current_user)

            logged_in = False
            current_user = None
            print(f"{remove_name[-1]}, Service closed")

    elif option == "8":
        if len(clients_list) >= park_spots:
            print(f"Sorry! There are no vacancies at the moment.")
        else:
            available_spots = park_spots - len(clients_list)
            print(f"Available spots: {available_spots}")

    elif option == "0":
        print("Closing the terminal")
        break   
            
             





