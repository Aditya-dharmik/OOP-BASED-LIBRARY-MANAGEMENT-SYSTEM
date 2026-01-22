import json
import os

class LibraryItem:
    def __init__(self, item_id, title, author, is_borrowed=False, **kwargs):
        self.item_id = item_id
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed

class PhysicalBook(LibraryItem):
    def __init__(self, item_id, title, author, shelf_location="A1", **kwargs):
        # We pass the core arguments to the parent
        super().__init__(item_id, title, author, kwargs.get('is_borrowed', False))
        self.shelf_location = shelf_location
        self.type = "Physical"

    def to_dict(self):
        return {
            "item_id": self.item_id,
            "title": self.title,
            "author": self.author,
            "is_borrowed": self.is_borrowed,
            "shelf_location": self.shelf_location,
            "type": "Physical"
        }

class EBook(LibraryItem):
    def __init__(self, item_id, title, author, file_format="PDF", **kwargs):
        super().__init__(item_id, title, author, kwargs.get('is_borrowed', False))
        self.file_format = file_format
        self.type = "E-Book"

    def to_dict(self):
        return {
            "item_id": self.item_id,
            "title": self.title,
            "author": self.author,
            "is_borrowed": self.is_borrowed,
            "file_format": self.file_format,
            "type": "E-Book"
        }

class LibraryManager:
    def __init__(self, storage_file='library.json'):
        self.storage_file = storage_file
        self.items = self.load_data()

    def load_data(self):
        if not os.path.exists(self.storage_file):
            return []
        try:
            with open(self.storage_file, 'r') as f:
                data = json.load(f)
                items = []
                for d in data:
                    # Logic to recreate the correct Class type
                    if d.get('type') == 'Physical':
                        items.append(PhysicalBook(**d))
                    else:
                        items.append(EBook(**d))
                return items
        except (json.JSONDecodeError, KeyError, TypeError):
            # If the JSON is malformed or keys are missing, start fresh
            return []

    def save_data(self):
        with open(self.storage_file, 'w') as f:
            json.dump([item.to_dict() for item in self.items], f, indent=4)

    def add_item(self, item_type, title, author, extra_val):
        # Generate a simple unique ID
        new_id = max([i.item_id for i in self.items], default=0) + 1
        if item_type == "physical":
            new_item = PhysicalBook(new_id, title, author, shelf_location=extra_val)
        else:
            new_item = EBook(new_id, title, author, file_format=extra_val)
        self.items.append(new_item)
        self.save_data()