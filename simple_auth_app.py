# simple_auth_app.py

# Simulated users (hardcoded)
users = {
    "kristen": "admin",
    "dillion": "user"
}

# Simulated login
def login(username):
    if username in users:
        role = users[username]
        print(f"Logged in as {username} ({role})")
        return role
    else:
        print("User not found.")
        return None

# Admin-only function
def admin_action(role):
    if role == "admin":
        print("Access granted: Admin panel opened.")
    else:
        print("Access denied: Admins only.")

# User-only function
def user_action(role):
    if role == "user":
        print("Access granted: User dashboard opened.")
    else:
        print("Access denied: Users only.")

# Main program
def main():
    print("=== Simple Authentication App ===")
    
    username = input("Enter username (kristen or dillion): ").strip()
    role = login(username)

    if role:
        print("\nChoose an action:")
        print("1. Admin action")
        print("2. User action")

        choice = input("Select option: ").strip()

        if choice == "1":
            admin_action(role)
        elif choice == "2":
            user_action(role)
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()