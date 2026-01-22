Library Management System (Flask + OOP)
I built this project to explore how Object-Oriented Programming (OOP) translates from a CLI environment to a functional web app. It’s a lightweight library manager that handles different book types through inheritance and manages state using local JSON persistence.

🛠 The Stack
Python 3 for core logic.

Flask to handle routing and the request-response cycle.

Jinja2 & Bootstrap 5 for a clean, responsive dashboard.

JSON for a flat-file database approach.

🧠 Core Architecture
The backend is designed around a strictly typed hierarchy:

The Base (LibraryItem): Defines the "blueprint" (ID, title, author, and status).

Inheritance in Action: PhysicalBook and EBook are subclasses. While both share core traits, PhysicalBook tracks physical shelf locations, and EBook manages digital file formats.

The Manager Class: Instead of putting logic in the routes, I used a LibraryManager class to handle data "hydration" (converting JSON strings back into live Python objects) and searching.

⚡ Technical Highlights
Serialization Logic: Every object includes a .to_dict() method, ensuring that when the state is saved to library.json, all unique child attributes (like file_format) are preserved.

Dynamic Search: The search feature filters the object list in memory, allowing for quick lookups by title or author without complex database queries.

State Management: Borrowing a book isn't just a UI change—it updates the object's internal boolean state and triggers an immediate sync to the local JSON file.
