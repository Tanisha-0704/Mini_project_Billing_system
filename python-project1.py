# Program to store and fetch user details using dictionary

# Step 1: Create an empty dictionary
users = {}

# Step 2: Take input for number of users
n = int(input("Enter number of users: "))

# Step 3: Store user details in dictionary
for i in range(n):
    user_id = input(f"Enter User ID for user {i+1}: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    users[user_id] = {"Name": name, "Age": age}

# Step 4: Search user by ID
search_id = input("Enter User ID to search: ")

# Step 5: Display result
if search_id in users:
    print("User Details:")
    print("ID:", search_id)
    print("Name:", users[search_id]["Name"])
    print("Age:", users[search_id]["Age"])
else:
    print("User ID not found!")