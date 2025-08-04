import os

def display_menu():
    print("\n NOTE TAKING APP")
    print("\n 1.VIEW NOTES")
    print("\n 2.ADD NOTE")
    print("\n 3.DELETE NOTE")
    print("\n 4.EXIT")


def view_notes():
    print("\n Existing Notes:")
    note_dir='notes'
    if not os.path.exists(note_dir):
        print("\n Note Doesnt Exist")
        return
    for filename in os.listdir(note_dir):
        with open(os.path.join(note_dir, filename),'r') as file:
            content= file.read()
            print(f"\n {filename[:-4]}: {content}")
            


def add_note():

    note_title = input("\n Enter the note title:")
    note_content = input("\n Enter the note content:")

    note_dir= 'notes'
    if not os.path.exists(note_dir):
        os.makedirs(note_dir)
    
    note_path = os.path.join(note_dir, f"{note_title}.txt")
    with open(note_path, 'a') as file:
        file.write(f"{note_content}\n")
        print(f"\n added note {note_title} successfully")

def delete_note():
    note_title = input("\n enter the note tile to delete:")
    note_dir = 'notes'
    note_path = os.path.join(note_dir ,f"{note_title}.txt")

    if os.path.exists(note_path):
        os.remove(note_path)
        print(f"\n deleted note {note_title} successfully")
    else:
        print(f"\n note {note_title} does not exist")

def main():
    while True:
        display_menu()
        choice = input("\n Enter your choice(1-4): ")
        if choice == '1':
            view_notes()
        elif choice == '2':
            add_note()
        elif choice == '3':
            delete_note()
        elif choice == '4':
            print("\n Exiting The App.Goodbye")
            break
        else:
            print("\n Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
