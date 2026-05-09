dogs = []

# Main Function
def main():
    menu()

# Menu Function
def menu():
    while True:
        print("\n--- Dog Rescue Menu ---")
        print("1. Add a Dog")
        print("2. View Dogs")
        print("3. Find Dog")
        print("4. Quit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            addDog()
        elif choice == '2':
            viewDogs()
        elif choice == '3':
            findDog()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

# Add Dog Function
def addDog():
    name = input("Enter Dog Name: ")
    breed = input("Enter Dog Breed: ")
    
    # Convert age and weight to numbers
    age = int(input("Enter Dog Age: "))
    weight = float(input("Enter Dog Weight: "))
    
    # Store dog information in a dictionary
    dog = {
        "Name": name,
        "Breed": breed,
        "Age": age,
        "Weight": weight
    }
    
    # Add dictionary to list
    dogs.append(dog)
    print("Dog added successfully!")

# View Dogs Function
def viewDogs():
    if len(dogs) == 0:
        print("\nNo dogs found.")
        return
    
    print("\n--- Dog List ---")
    print("-" * 50)
    
    for dog in dogs:
        print(f"Name: {dog['Name']}")
        print(f"Breed: {dog['Breed']}")
        print(f"Age: {dog['Age']}")
        print(f"Weight: {dog['Weight']}")
        print("-" * 50)

# Find Dog Function
def findDog():
    search_name = input("Enter dog name to search: ")
    found = False
    
    for dog in dogs:
        if dog['Name'].lower() == search_name.lower():
            print("\n--- Dog Found! ---")
            print(f"Name: {dog['Name']}")
            print(f"Breed: {dog['Breed']}")
            print(f"Age: {dog['Age']}")
            print(f"Weight: {dog['Weight']}")
            print("-" * 50)
            found = True
            break
    
    if not found:
        print("Dog not found.")

# Start Program
if __name__ == "__main__":
    main()
