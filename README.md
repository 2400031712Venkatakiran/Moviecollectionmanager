# Movie Collection Manager

A command-line Python application for maintaining a small in-memory movie collection.

## Features

- Add a movie with an ID, title, genre, and rating.
- Display the collection.
- Search for a movie by ID.
- Delete a movie by ID.

## Technologies

- Python
- Object-oriented programming
- In-memory lists and classes

## Project structure

```text
.
├── main.py
└── README.md
```

## Run

Use Python 3:

```bash
python main.py
```

Follow the numbered menu in the terminal to manage movie records.

## Data and limitations

Movie records are stored in memory and are lost when the process exits. The current project does not include persistent storage, a web interface, or automated tests.

## Possible improvements

- Validate IDs and ratings.
- Persist records to a file or database.
- Add unit tests for collection operations.
- Improve empty-collection and invalid-input handling.

## Learning outcomes

Classes, object composition, list operations, and menu-driven command-line interaction.