# Simplified Organizational Hierarchy and Workload Redistribution System
# Project 21 - uses a tree represented by employee dictionaries.

employees = {
    "E1": {"name":"Director", "role":"Director", "manager":None, "skills":["management"], "workload":2, "capacity":10, "tasks":[]},
    "E2": {"name":"Anita", "role":"Department Head", "manager":"E1", "skills":["python","database"], "workload":4, "capacity":10, "tasks":["Prepare report"]},
    "E3": {"name":"Rahul", "role":"Team Leader", "manager":"E2", "skills":["python"], "workload":5, "capacity":8, "tasks":["Develop login page"]},
    "E4": {"name":"Priya", "role":"Employee", "manager":"E2", "skills":["database","python"], "workload":3, "capacity":8, "tasks":["Create student table"]},
    "E5": {"name":"Aman", "role":"Team Leader", "manager":"E1", "skills":["design"], "workload":7, "capacity":8, "tasks":["Design screen"]},
    "E6": {"name":"Riya", "role":"Employee", "manager":"E5", "skills":["design","testing"], "workload":2, "capacity":8, "tasks":["Test screen"]}
}

def subordinates(emp_id):
    result = []
    for person, data in employees.items():
        if data["manager"] == emp_id:
            result.append(person)
            result.extend(subordinates(person))
    return result

def show_tree(emp_id="E1", level=0):
    data = employees[emp_id]
    print("  " * level + f"- {data['name']} ({emp_id})")
    for child, info in employees.items():
        if info["manager"] == emp_id:
            show_tree(child, level + 1)

def supervisor_chain(emp_id):
    chain = []
    manager = employees[emp_id]["manager"]
    while manager is not None:
        chain.append(manager)
        manager = employees[manager]["manager"]
    return chain

def total_workload(emp_id):
    total = employees[emp_id]["workload"]
    for person in subordinates(emp_id):
        total += employees[person]["workload"]
    return total

def show_overloaded():
    found = False
    for emp_id, data in employees.items():
        if data["workload"] > data["capacity"]:
            print(data["name"], "is overloaded:", data["workload"], "/", data["capacity"])
            found = True
    if not found:
        print("No overloaded employees.")

def redistribute_task(unavailable_id, task, hours, skill):
    for emp_id, data in employees.items():
        remaining = data["capacity"] - data["workload"]
        if emp_id != unavailable_id and skill.lower() in data["skills"] and remaining >= hours:
            data["tasks"].append(task)
            data["workload"] += hours
            print("Task assigned to", data["name"])
            return
    print("No suitable employee found. Task remains unassigned.")

def transfer_employee(emp_id, new_manager):
    if emp_id not in employees or new_manager not in employees or emp_id == "E1":
        print("Invalid employee or supervisor.")
        return
    if new_manager == emp_id or new_manager in subordinates(emp_id):
        print("Transfer rejected: it would create a circular hierarchy.")
        return
    employees[emp_id]["manager"] = new_manager
    print("Supervisor updated.")

def nearest_common_supervisor(first, second):
    if first not in employees or second not in employees:
        print("Invalid employee ID.")
        return
    first_chain = supervisor_chain(first)
    second_chain = supervisor_chain(second)
    for person in first_chain:
        if person in second_chain:
            print("Nearest common supervisor:", employees[person]["name"], person)
            return
    print("No common supervisor found.")

def show_details():
    for emp_id, data in employees.items():
        print(f"\n{emp_id}: {data['name']} ({data['role']})")
        print("Supervisor:", data["manager"])
        print("Skills:", ", ".join(data["skills"]))
        print("Workload:", data["workload"], "/", data["capacity"], "hours")
        print("Tasks:", data["tasks"])

def main():
    while True:
        print("\n=== ORGANIZATION MANAGEMENT SYSTEM ===")
        print("1 Show hierarchy")
        print("2 Find subordinates")
        print("3 Show supervisor chain")
        print("4 Total workload under a supervisor")
        print("5 Check overloaded employees")
        print("6 Redistribute a task")
        print("7 Transfer employee")
        print("8 Find nearest common supervisor")
        print("9 Show employee details")
        print("0 Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            show_tree()
        elif choice == "2":
            emp = input("Supervisor ID: ").upper().strip()
            if emp in employees:
                print("Subordinates:", subordinates(emp))
            else:
                print("Invalid ID.")
        elif choice == "3":
            emp = input("Employee ID: ").upper().strip()
            if emp in employees:
                print("Supervisor chain:", supervisor_chain(emp))
            else:
                print("Invalid ID.")
        elif choice == "4":
            emp = input("Supervisor ID: ").upper().strip()
            if emp in employees:
                print("Total workload:", total_workload(emp), "hours")
            else:
                print("Invalid ID.")
        elif choice == "5":
            show_overloaded()
        elif choice == "6":
            unavailable = input("Unavailable employee ID: ").upper().strip()
            task = input("Task description: ").strip()
            try:
                hours = float(input("Task hours: "))
                skill = input("Required skill: ").lower().strip()
                if unavailable in employees and task and hours > 0 and skill:
                    redistribute_task(unavailable, task, hours, skill)
                else:
                    print("Enter valid task details.")
            except ValueError:
                print("Hours must be numeric.")
        elif choice == "7":
            transfer_employee(input("Employee ID: ").upper().strip(),
                              input("New supervisor ID: ").upper().strip())
        elif choice == "8":
            nearest_common_supervisor(input("First employee ID: ").upper().strip(),
                                      input("Second employee ID: ").upper().strip())
        elif choice == "9":
            show_details()
        elif choice == "0":
            print("Program ended.")
            break
        else:
            print("Invalid menu choice.")

if __name__ == "__main__":
    main()
