from console_ui import (
    show_welcome,
    show_menu,
    get_issue,
    get_priority,
    get_valid_ticket_id,
    view_tickets,
    display_ticket,
    display_ticket_history
)


from database import (
    get_ticket_by_id,
    insert_ticket,
    update_ticket_status_with_history,
    get_all_tickets,
    get_ticket_history
)



def main():
    show_welcome()
         
    while True:
        show_menu()  
        option=input("Select an option: ")
        if option=='1':

            print("\nOption 1 → Creating ticket..\n")
            issue=get_issue()
            priority=get_priority()
            ticket_id = insert_ticket(issue,priority)
            display_ticket(issue, priority, ticket_id)
            
        elif option=='2':
            print("\nOption 2 → Viewing tickets...\n")
            view_tickets(get_all_tickets())
        elif option=='3':
            
            while True:
                ticket_id=get_valid_ticket_id(
                    input("Enter ticket ID: ")
                )
                if ticket_id is False:
                    continue

                found_ticket = get_ticket_by_id(ticket_id)
                
                if found_ticket is None:
                    print("Ticket not found!")
                    continue
                break
            allowed_statuses=["open","in progress", "closed"]
            while True:
                new_status = input("Enter new status: ")
                normalized_status = new_status.strip().lower()
                if normalized_status not in allowed_statuses:
                    print("Invalid status!")
                    continue
                update_success = update_ticket_status_with_history(ticket_id, normalized_status)
                if update_success == "no_change":
                    print("\nThis ticket already has that status!\n")
                    continue
                elif update_success == "updated":
                    print("Ticket status updated successfully!\n")
                    break
                elif update_success == "not_found":
                    print("\nTicket not found!\n")
                    break
        elif option == '4':
            while True:
                ticket_id=get_valid_ticket_id(
                    input("\nEnter ticket ID: ")
                )
                if ticket_id is False:
                    continue
                found_ticket = get_ticket_by_id(ticket_id)
                
                if found_ticket is None:
                    print("Ticket not found!")
                    continue
                break
            display_ticket_history(get_ticket_history(ticket_id))
        elif option=='5':
            print("\nOption 5 → Goodbye!\n")
            break
        else:
            print("\nOther input → Invalid option!\n")

if __name__ == "__main__":
    main()


