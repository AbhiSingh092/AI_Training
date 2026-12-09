
organization = {
    "employees": {
        "E101": {
            "name": "Amit",
            "skills": ["Python", "SQL"],
            "projects": {
                "P1": {"hours": 120, "rating": 4.5},
                "P2": {"hours": 60, "rating": 4.0}
            }
        },
        "E102": {
            "name": "Rahul",
            "skills": ["Java", "Python"],
            "projects": {
                "P1": {"hours": 80, "rating": 4.2}
            }
        },
        "E103": {
            "name": "Priya",
            "skills": ["SQL", "Excel"],
            "projects": {}
        },
        "E104": {
            "name": "Neha",
            "skills": ["Python", "SQL"],
            "projects": {
                "P1": {"hours": 100, "rating": 4.1}
            }
        }
    },

    "projects": {
        "P1": {"name": "AI Platform", "budget": 500000},
        "P2": {"name": "Data Migration", "budget": 200000}
    }
}


# A. Add Employee
def add_employee():
    emp_id = input("Enter Employee ID: ")

    if emp_id in organization["employees"]:
        print("Employee already exists!")
    else:
        name = input("Enter Employee Name: ")

        organization["employees"][emp_id] = {
            "name": name,
            "skills": [],
            "projects": {}
        }

        print("Employee added successfully!")


# Update Employee Skills
def update_skills():
    emp_id = input("Enter Employee ID: ")

    if emp_id in organization["employees"]:
        skill = input("Enter Skill: ")

        skills = organization["employees"][emp_id]["skills"]

        if skill not in skills:
            skills.append(skill)
            print("Skill added successfully!")
        else:
            print("Skill already exists!")
    else:
        print("Invalid Employee ID!")


# B. Assign Project
def assign_project():
    emp_id = input("Enter Employee ID: ")
    project_id = input("Enter Project ID: ")

    if emp_id in organization["employees"] and project_id in organization["projects"]:

        hours = float(input("Enter Hours Worked: "))
        rating = float(input("Enter Performance Rating (0-5): "))

        if hours > 0 and 0 <= rating <= 5:
            organization["employees"][emp_id]["projects"][project_id] = {
                "hours": hours,
                "rating": rating
            }

            print("Project assigned/updated successfully!")
        else:
            print("Invalid hours or rating!")

    else:
        print("Invalid Employee ID or Project ID!")


# C. Calculate Performance Score
def calculate_score(emp_id):
    projects = organization["employees"][emp_id].get("projects", {})

    total_hours = 0
    total_score = 0

    for project in projects.values():
        total_hours += project["hours"]
        total_score += project["hours"] * project["rating"]

    if total_hours == 0:
        return 0

    return total_score / total_hours


# D. Find Top Performer
def top_performer():
    scores = {
        emp_id: calculate_score(emp_id)
        for emp_id, emp in organization["employees"].items()
        if emp.get("projects")
    }

    if len(scores) == 0:
        print("No employee has a project!")
    else:
        top_id = max(scores, key=scores.get)

        name = organization["employees"][top_id]["name"]

        print("Top Performer:", top_id, name)
        print("Performance Score:", round(scores[top_id], 2))


# E. Skill-Based Search
def search_by_skills():
    required_skills = input("Enter required skills (comma separated): ").split(",")

    required_skills = [skill.strip() for skill in required_skills]

    print("Employees with required skills:")

    found = False

    for emp_id, emp in organization["employees"].items():

        if all(skill in emp["skills"] for skill in required_skills) and len(emp["projects"]) > 0:
            print(emp_id, emp["name"])
            found = True

    if found == False:
        print("No matching employee found!")


# F. Project Utilization Report
def project_report():

    for project_id, project in organization["projects"].items():

        total_hours = 0
        total_rating = 0
        count = 0

        for emp in organization["employees"].values():

            details = emp.get("projects", {}).get(project_id)

            if details:
                total_hours += details["hours"]
                total_rating += details["rating"]
                count += 1

        if count > 0:
            avg_rating = total_rating / count
        else:
            avg_rating = 0

        print("\nProject ID:", project_id)
        print("Project Name:", project["name"])
        print("Total Hours:", total_hours)
        print("Employees:", count)
        print("Average Rating:", round(avg_rating, 2))


# Main Menu
while True:

    print("\n===== RESOURCE MANAGEMENT SYSTEM =====")
    print("1. Add Employee")
    print("2. Update Skills")
    print("3. Assign Project")
    print("4. Performance Score")
    print("5. Top Performer")
    print("6. Search By Skills")
    print("7. Project Report")
    print("8. Exit")

    choice = input("Enter your choice: ")

    try:
        match choice:

            case "1":
                add_employee()

            case "2":
                update_skills()

            case "3":
                assign_project()

            case "4":
                emp_id = input("Enter Employee ID: ")

                if emp_id in organization["employees"]:
                    score = calculate_score(emp_id)
                    print("Performance Score:", round(score, 2))
                else:
                    print("Invalid Employee ID!")

            case "5":
                top_performer()

            case "6":
                search_by_skills()

            case "7":
                project_report()

            case "8":
                print("Thank You!")
                break

            case _:
                print("Invalid Choice!")

    except ValueError:
        print("Please enter a valid number!")
