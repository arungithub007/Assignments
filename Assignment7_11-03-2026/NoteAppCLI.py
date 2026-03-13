#CLI_inputs_note.py
from NoteApp import NoteApp

app = NoteApp()

while True:
    print('''
    Notes Saver Application
    -----------------------
    1. Add Note
    2. Edit Note
    3. Delete Note
    4. View Notes
    0. Exit
    ''')
    choice = input("Enter your choice: ")

    if choice == "0":
        print("Exiting Notes Saver. Goodbye!")
        break

    elif choice == "1":
        title = input("Enter note title: ")
        content = input("Enter note content: ")
        app.add_note(title, content)

    elif choice == "2":
        note_id = input("Enter note ID to edit: ")
        title = input("Enter new title: ")
        content = input("Enter new content: ")
        app.edit_note(note_id, title, content)

    elif choice == "3":
        note_id = input("Enter note ID to delete: ")
        app.delete_note(note_id)

    elif choice == "4":
        app.view_notes()

    else:
        print("Invalid choice, please try again.")

