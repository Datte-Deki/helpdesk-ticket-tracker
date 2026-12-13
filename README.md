# IT Helpdesk Ticket Tracker

A desktop application built with Python, PySide6, and SQLite for managing IT support tickets.

The application allows users to create tickets, track their status, search and filter requests, and review the history of status changes.

## Download for Windows

Download the latest Windows release:

[Download IT Helpdesk Tracker](https://github.com/Datte-Deki/helpdesk-ticket-tracker/releases/latest)

### How to run

1. Download the Windows ZIP archive from Releases.
2. Extract the archive.
3. Open the `HelpdeskTracker` folder.
4. Run `HelpdeskTracker.exe`.

No Python installation required.

## Features

- **Ticket Management:** Create and view IT support tickets.
- **Status Tracking:** Update ticket statuses (Open, In Progress, Closed).
- **Priority Levels:** Low, Medium, and High.
- **Search & Filtering:** Search tickets by issue and filter by status or priority.
- **Ticket Details:** View information about a selected ticket.
- **Status History:** Track status changes with timestamps.
- **Activity History:** View the history of changes across all tickets.
- **Input Validation:** Prevent empty ticket descriptions.
- **Error Handling:** Handle database errors and invalid operations.
- **Dark UI:** Desktop interface designed using Qt Designer and Qt Style Sheets.

## Technologies Used

- Python
- PySide6 (Qt for Python)
- SQLite
- SQL
- Qt Designer
- Qt Style Sheets (QSS)

## Installation

**1. Install the dependencies**

`python -m pip install -r requirements.txt`

**2. Initialize the database**

`python db_setup.py`

**3. Run the application**

`python gui.py`

The database is stored locally using SQLite.

## Project Structure

- `gui.py` — Graphical interface and event handling.
- `database.py` — Database operations and SQL queries.
- `db_setup.py` — Database initialization.
- `main.py` — Command-line version of the application.
- `main_window.ui` — Main application window.
- `new_ticket_dialog.ui` — Ticket creation dialog.
- `history_dialog.ui` — Activity history dialog.
- `styles/` — Qt stylesheets.
- `assets/` — Application icons and resources.


## Screenshots

### Main Window
![Main Window](assets/screenshots/main-window.png)

### New Ticket
![New Ticket Dialog](assets/screenshots/new-ticket.png)

### Activity History
![Activity History](assets/screenshots/activity-history.png)


## Project Purpose

This project was developed as part of my IT learning and portfolio development. Its purpose is to strengthen my practical experience with Python programming, SQL databases, graphical user interfaces, event-driven programming, and application development.