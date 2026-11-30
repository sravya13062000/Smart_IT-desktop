# ==========================================
# Smart IT Helpdesk Analytics Project
# Part A - Python Practical
# ==========================================

import json

# ==========================================
# Task A1 - Hard-coded Dataset
# ==========================================

tickets = [
    {"ticket_id": 101, "employee": "Rahul", "department": "HR", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 6, "sla_hours": 8},
    {"ticket_id": 102, "employee": "Priya", "department": "Finance", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 30, "sla_hours": 24},
    {"ticket_id": 103, "employee": "Amit", "department": "IT", "category": "Access", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 4},
    {"ticket_id": 104, "employee": "Neha", "department": "Sales", "category": "Network", "priority": "Critical", "status": "Closed", "resolution_hours": 5, "sla_hours": 4},
    {"ticket_id": 105, "employee": "Rohan", "department": "HR", "category": "Software", "priority": "Low", "status": "Closed", "resolution_hours": 20, "sla_hours": 48},
    {"ticket_id": 106, "employee": "Anjali", "department": "Finance", "category": "Hardware", "priority": "Medium", "status": "Closed", "resolution_hours": 12, "sla_hours": 24},
    {"ticket_id": 107, "employee": "Arjun", "department": "Sales", "category": "Access", "priority": "High", "status": "Closed", "resolution_hours": 3, "sla_hours": 4},
    {"ticket_id": 108, "employee": "Meera", "department": "IT", "category": "Network", "priority": "Medium", "status": "Open", "resolution_hours": None, "sla_hours": 8},
    {"ticket_id": 109, "employee": "Kabir", "department": "Finance", "category": "Access", "priority": "Critical", "status": "Closed", "resolution_hours": 10, "sla_hours": 8},
    {"ticket_id": 110, "employee": "Isha", "department": "HR", "category": "Network", "priority": "Low", "status": "Closed", "resolution_hours": 40, "sla_hours": 48},
    {"ticket_id": 111, "employee": "Dev", "department": "IT", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 9, "sla_hours": 8},
    {"ticket_id": 112, "employee": "Sara", "department": "Sales", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 18, "sla_hours": 24},
    {"ticket_id": 113, "employee": "Nikhil", "department": "Finance", "category": "Network", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 12},
    {"ticket_id": 114, "employee": "Pooja", "department": "HR", "category": "Access", "priority": "Medium", "status": "Closed", "resolution_hours": 7, "sla_hours": 8},
    {"ticket_id": 115, "employee": "Vikram", "department": "IT", "category": "Software", "priority": "Critical", "status": "Closed", "resolution_hours": 2, "sla_hours": 4},
    {"ticket_id": 116, "employee": "Tara", "department": "Sales", "category": "Hardware", "priority": "Low", "status": "Open", "resolution_hours": None, "sla_hours": 24}
]

# ==========================================
# Task 1 - Print All Ticket IDs
# ==========================================

print("\nTask 1 - Ticket IDs")
for ticket in tickets:
    print(ticket["ticket_id"])

# ==========================================
# Task 2 - Total Number of Tickets
# ==========================================

total_tickets = len(tickets)

print("\nTask 2 - Total Tickets")
print(total_tickets)

# ==========================================
# Task 3 - Count Open and Closed Tickets
# ==========================================

open_count = 0
closed_count = 0

for ticket in tickets:
    if ticket["status"] == "Open":
        open_count += 1
    else:
        closed_count += 1

print("\nTask 3 - Open and Closed Tickets")
print("Open:", open_count)
print("Closed:", closed_count)

# ==========================================
# Task 4 - Count Tickets by Priority
# ==========================================

priority_count = {}

for ticket in tickets:
    priority = ticket["priority"]

    if priority in priority_count:
        priority_count[priority] += 1
    else:
        priority_count[priority] = 1

print("\nTask 4 - Priority Count")
print(priority_count)

# ==========================================
# Task 5 - Count Tickets by Department
# ==========================================

department_count = {}

for ticket in tickets:
    department = ticket["department"]

    if department in department_count:
        department_count[department] += 1
    else:
        department_count[department] = 1

print("\nTask 5 - Department Count")
print(department_count)

# ==========================================
# Task 6 - Count Tickets by Category
# ==========================================

category_count = {}

for ticket in tickets:
    category = ticket["category"]

    if category in category_count:
        category_count[category] += 1
    else:
        category_count[category] = 1

print("\nTask 6 - Category Count")
print(category_count)

# ==========================================
# Task 7 - Average Resolution Time
# ==========================================

total_hours = 0
count = 0

for ticket in tickets:
    if ticket["resolution_hours"] is not None:
        total_hours += ticket["resolution_hours"]
        count += 1

average_resolution = total_hours / count

print("\nTask 7 - Average Resolution Time")
print(average_resolution)

# ==========================================
# Task 8 - Find SLA Breaches
# ==========================================

sla_breaches = []

for ticket in tickets:
    if (
        ticket["status"] == "Closed"
        and ticket["resolution_hours"] > ticket["sla_hours"]
    ):
        sla_breaches.append(ticket["ticket_id"])

print("\nTask 8 - SLA Breaches")
print(sla_breaches)
print("Total Breaches:", len(sla_breaches))

# ==========================================
# Task 9 - Display Critical Tickets
# ==========================================

print("\nTask 9 - Critical Tickets")

for ticket in tickets:
    if ticket["priority"] == "Critical":
        print(ticket["employee"], "-", ticket["ticket_id"])

# ==========================================
# Task 10 - Function: count_by_status()
# ==========================================

def count_by_status(tickets, status):

    valid_status = ["Open", "Closed"]

    if status not in valid_status:
        return "Invalid Status"

    count = 0

    for ticket in tickets:
        if ticket["status"] == status:
            count += 1

    return count


print("\nTask 10 - count_by_status()")
print("Open:", count_by_status(tickets, "Open"))
print("Closed:", count_by_status(tickets, "Closed"))

# ==========================================
# Task 11 - Function: get_sla_breaches()
# ==========================================

def get_sla_breaches(tickets):

    breached = []

    for ticket in tickets:
        if (
            ticket["status"] == "Closed"
            and ticket["resolution_hours"] > ticket["sla_hours"]
        ):
            breached.append(ticket["ticket_id"])

    return breached


print("\nTask 11 - get_sla_breaches()")
print(get_sla_breaches(tickets))

# ==========================================
# Task 12 - Function: department_summary()
# ==========================================

def department_summary(tickets):

    summary = {}

    for ticket in tickets:
        dept = ticket["department"]

        if dept in summary:
            summary[dept] += 1
        else:
            summary[dept] = 1

    return summary


print("\nTask 12 - department_summary()")
print(department_summary(tickets))

# ==========================================
# Task 13 - Handle Invalid Status
# ==========================================

print("\nTask 13 - Invalid Status Check")
print(count_by_status(tickets, "Pending"))

# ==========================================
# Task 14 - Create Report Dictionary
# ==========================================

report = {
    "total": len(tickets),
    "open": count_by_status(tickets, "Open"),
    "closed": count_by_status(tickets, "Closed"),
    "sla_breaches": len(get_sla_breaches(tickets)),
    "average_resolution_hours": average_resolution
}

print("\nTask 14 - Report Dictionary")
print(report)

# ==========================================
# Task 15 - Convert Report to JSON
# ==========================================

report_json = json.dumps(report, indent=4)

print("\nTask 15 - JSON Report")
print(report_json)