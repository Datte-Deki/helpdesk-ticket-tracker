def show_welcome():
    print("Welcome to IT Helpdesk!")


def get_issue():
    issue = ""
    while not issue.strip():
        issue=input("Enter your issue: ")
        if not issue.strip():
            print("Issue cannot be empty! Try again.\n")
    return issue.strip()


def get_priority():
    
    is_valid_priority = False
    while not is_valid_priority: 
        priority=input("Enter priotity (Low/Medium/High): ")  
        normalized_priority=priority.strip().lower()
        if normalized_priority == "high":
            is_valid_priority = True
            print("\nUrgent ticket!\n")
        elif normalized_priority == "medium":
            is_valid_priority = True
            print("\nNormal priority ticket.\n")
        elif normalized_priority == "low":
            is_valid_priority = True
            print("\nLow priority ticket.\n")
        else:
            print("\nInvalid priority!")
    return normalized_priority
    
def view_tickets(tickets):
    if not tickets:
        print("\nNo tickets found.\n")
        return
    for current_ticket in tickets:
        print(
        f"Ticket #{current_ticket['id']}\n"
        f"Issue: {current_ticket['issue']}\n"
        f"Priority: {current_ticket['priority']}\n"
        f"Status: {current_ticket['status']}\n"
        )

def display_ticket(issue, priority, ticket_id):
    print(f"\nTicket #{ticket_id} created succesfully!")
    print(f"Issue: {issue}")
    print(f"Priority: {priority}\n")

def show_menu():
    print(
            f"===== IT HELPDESK =====\n"
            f"1. Create ticket\n"
            f"2. View tickets\n"
            f"3. Update ticket status\n"
            f"4. View ticket history\n"
            f"5. Exit\n\n"
        )

def check_for_int(number):
    if not isinstance(number,int):
        raise TypeError("Number must be an integer")
    if number<=0:
        raise ValueError("Value must be greater than zero")


def get_valid_ticket_id(number):
    try:
        converted_number = int(number)
        check_for_int(converted_number)
        return converted_number
    except (TypeError, ValueError) as error:
        print(f"Error: {error}")
        return False

def display_ticket_history(history):
    if not history:
        print("\nNo history found.\n")
        return
    for ticket in history:
        print(
        f"{ticket["old_status"]} -> {ticket["new_status"]}"
        f"\nChanged at: {ticket["changed_at"]}\n"  
        )

