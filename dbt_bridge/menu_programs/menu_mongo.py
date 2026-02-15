from pymongo import MongoClient

print("STARTED MONGO MENU")

client = MongoClient("mongodb://localhost:27017/")
db = client["dbt_student_mongo"]
collection = db["students"]

while True:
    print("\n===== STUDENT MENU (MongoDB) =====")
    print("1. View Students")
    print("2. Add Student")
    print("3. Update Student Status")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ").strip()

    if choice == "1":
        print("\n--- Students ---")
        for doc in collection.find():
            print(doc)

    elif choice == "2":
        sid = input("Student ID (e.g., S200): ")
        name = input("Name: ")
        email = input("Email: ")
        reg = input("Register number: ")
        course = input("Course: ")
        batch = input("Batch: ")
        dept = input("Department: ")
        status = input("Status (Active/Inactive): ")

        student = {
            "_id": sid,
            "name": name,
            "email": email,
            "register_number": reg,
            "course": course,
            "batch": batch,
            "department": dept,
            "status": status
        }

        collection.insert_one(student)
        print("✅ Student added!")

    elif choice == "3":
        sid = input("Student ID to update: ")
        new_status = input("New Status: ")
        collection.update_one(
            {"_id": sid},
            {"$set": {"status": new_status}}
        )
        print("✅ Status updated!")

    elif choice == "4":
        sid = input("Student ID to delete: ")
        collection.delete_one({"_id": sid})
        print("✅ Student deleted!")

    elif choice == "5":
        break

    else:
        print("Invalid choice")

print("Program Ended")
