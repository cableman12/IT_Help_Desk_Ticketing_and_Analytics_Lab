
tickets = []
ticket_id = 1000
categories = [
    "hardware",
    "software",
    "network",
    "account access"
]
def create_ticket(tickets):
    global ticket_id
    print(f"please enter the following information to create a new ticket:")
    user = input("Enter the ticket owner: ")
    while True:
        category = input("Enter the ticket category (hardware, software, network, account access): ").lower()
        if category not in categories:
            print(f"Invalid category. Please select from the following: {', '.join(categories)}")
        else:
            break
    while True:
        priority = input("Enter the ticket priority (low, medium, high): ").lower()
        if priority not in ["low", "medium", "high"]:
            print(f"Invalid priority. Please select from the following: low, medium, high")
        else:
            break
    while True: 
        status = input("Enter the ticket status (open, in progress, closed): ").lower()
        if status not in ["open", "in progress", "closed"]:
            print(f"Invalid status. Please select from the following: open, in progress, closed")
        else:
            break
    description = input("Enter the ticket description: ")
    ticket_id+=1
    new_ticket = {
        "id": ticket_id,
        "owner": user,
        "category": category,
        "priority": priority,
        "status": status,
        "description": description
    }

    tickets.append(new_ticket)
    print(f"\nTicket {new_ticket['id']} created successfully.\n")

def search_ticket(tickets):
    ticket_id = input("Enter the ticket ID to search: ")
    for ticket in tickets:
        if str(ticket['id']) == ticket_id:
            print(f"\nTicket found:\n")
            print(
                f"{'Ticket ID |':<12}"
                f"{'Owner     |':<15}"
                f"{'Category  |':<15}"
                f"{'Priority  |':<15}"
                f"{'Status    |':<15}"
            )
            print(
                f"{ticket['id']:<12}"
                f"{ticket['owner']:<15}"
                f"{ticket['category']:<15}"
                f"{ticket['priority']:<15}"
                f"{ticket['status']:<15}"
            )
            print(f"Description: {ticket['description']}" )
            print("-" * 72)
            return ticket

    print(f"\nTicket ID: {ticket_id} not found.\n")
    return 

def display_tickets(tickets):

    if not tickets:
        print("\nNo tickets available to display.\n")
        return

    print(
        f"\n"
        f"{'Ticket ID |':<12}"
        f"{'Owner     |':<15}"
        f"{'Category  |':<15}"
        f"{'Priority  |':<15}"
        f"{'Status    |':<15}"
    )
    print("-" * 72)
    if len(tickets) == 0:
        print(f"No tickets available to display.\n")
        return 0
        
    for ticket in tickets:
        print(
            f"{ticket['id']:<12}"
            f"{ticket['owner']:<15}"
            f"{ticket['category']:<15}"
            f"{ticket['priority']:<15}"
            f"{ticket['status']:<15}"
        )
        print(f"Description: {ticket['description']}" )
        print("-" * 72)

    return 0

def update_ticket(tickets):
    ticket = search_ticket(tickets)
    if ticket:
        while True:
            print(f"what would you like to update for ticket ID {ticket['id']}?\n")
            print(f"1. Owner\n2. Category\n3. Priority\n4. Status\n5. Description\n6. Exit\n")

            option = input("Enter your choice (1-6): ")
            match option:
                # owner option
                case "1":
                    new_owner = input("Enter the new owner: ")
                    ticket['owner'] = new_owner
                # category option
                case "2":
                    while True:
                        new_category = input("Enter the new category (hardware, software, network, account access): ").lower()
                        if new_category not in categories:
                            print(f"Invalid category. Please select from the following: {', '.join(categories)}")
                        else:
                            ticket['category'] = new_category
                            break
                # priority option
                case "3":
                    while True:
                        new_priority = input("Enter new priority level").lower()
                        if new_priority not in ["low", "medium", "high"]:
                            print(f"Invalid priority level. Please select from the following: low, medium,  high")
                        else:
                            ticket['priority'] = new_priority
                            break
                # status option
                case '4':
                    while True:
                        new_status = input("Enter new status of ticket").lower()
                        if new_status not in ["open", "in progress", "closed"]:
                            print(f"Invalid status. Please select from the following: open, in progress, closed")
                        else:
                            ticket['status'] = new_status
                            break
                # description option
                case '5':
                    new_description = input("Enter new description. (Type cancel if you don't want to change description):\n")
                    if new_description == 'cancel':
                        print(f"Canceling description change")
                    else:
                        ticket['description'] = new_description
                case '6':
                    print(f"Canceling change\nGoing back to main menu....")
                    return
                case _:
                    print("Invalid option. Please select 1-6.")
    return

def delete_ticket(tickets):
    ticket = search_ticket(tickets)
    if ticket:
        print(f"Are you sure you want to delete Ticket #{ticket['id']}? (yes/no)")
        delete_choice = input().lower()
        match delete_choice:
            case 'yes':
                tickets.remove(ticket)
                print(f"Deletion of Ticket #{ticket['id']} success")
            case _:
                print(f"Deletion of Ticket #{ticket['id']} Canceled")
    return

def display_menu():
    print(f"Welcome to the Ticket Management System\nSelect an option from the menu below:")
    print(f"1. Create Ticket")
    print(f"2. View Tickets")
    print(f"3. Update Ticket")
    print(f"4. Delete Ticket")
    print(f"5. Exit\n")

    while True:
        print(f"************************************************")
        menu_choice = input("Enter your choice (1-5): ")
        if menu_choice == "1":
            #create ticket
            print(f"Creating a new ticket...\n")
            create_ticket(tickets)
            
        elif menu_choice == "2":
            #view tickets
            print(f"\nDisplaying all tickets:\n")
            display_tickets(tickets)
        elif menu_choice == "3":
            #update ticket
            print(f"\nUpdating a ticket...\n")
            update_ticket(tickets)
        elif menu_choice == "4":
            #delete ticket
            print(f"\nDeleting a ticket...\n")
            delete_ticket(tickets)
        elif menu_choice == "5":
            #exit
            break
        else:
            print(f"\nInvalid choice. Please select a valid option from the menu.\n")


display_menu()