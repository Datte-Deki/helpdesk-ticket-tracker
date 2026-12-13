import sys

import sqlite3

from pathlib import Path

from PySide6.QtGui import QColor, QBrush, QIcon

from PySide6.QtCore import QDir

from PySide6.QtWidgets import (
    QApplication, 
    QTableWidget, 
    QTableWidgetItem, 
    QHeaderView,
    QLabel,
    QComboBox,
    QPushButton,
    QListWidget,
    QTextEdit,
    QMessageBox,
    QDialog,
    QLineEdit
)
from PySide6.QtUiTools import QUiLoader

from db_setup import initialize_database

from database import (
get_all_tickets,
get_ticket_by_id,
get_all_ticket_history,
update_ticket_status_with_history,
get_ticket_history,
insert_ticket,
get_runtime_db_path
)


BASE_DIR = Path(__file__).resolve().parent

initialize_database(get_runtime_db_path())

app = QApplication([])

QDir.setCurrent(str(BASE_DIR))

#Load Theme
qss_path = BASE_DIR / "styles" / "dark.qss"
app.setStyleSheet(qss_path.read_text(encoding="utf-8"))


loader = QUiLoader()

loader.setWorkingDirectory(QDir(str(BASE_DIR)))

window = loader.load(str(BASE_DIR / "main_window.ui"))

if window is None:
    raise RuntimeError(loader.errorString())

icon_path = BASE_DIR / "assets" / "icons" / "app_icon.ico"

app.setWindowIcon(QIcon(str(icon_path)))
window.setWindowIcon(QIcon(str(icon_path)))





table = window.findChild(QTableWidget, "ticketsTableWidget")

header = table.horizontalHeader()

header.setStretchLastSection(False)

table.setColumnWidth(0, 65)
table.setColumnWidth(2, 120)
table.setColumnWidth(3, 140)

header.setSectionResizeMode(1, QHeaderView.Stretch)

table.verticalHeader().hide()



id_label = window.findChild(QLabel, "ticketIdValueLabel")
issue_label = window.findChild(QLabel, "ticketIssueValueLabel")
priority_label = window.findChild(QLabel, "ticketPriorityValueLabel")
status_label = window.findChild(QLabel, "ticketStatusValueLabel")

status_combo = window.findChild(QComboBox, "ticketStatusCombo")

update_button = window.findChild(QPushButton, "updateStatusButton")
update_button.setEnabled(False)

history_list = window.findChild(QListWidget, "ticketHistoryList")

sidebar_new_button = window.findChild(QPushButton, "newTicketButton")
header_new_button = window.findChild(QPushButton, "createTicketButton")

search_input = window.findChild(QLineEdit, "ticketSearchInput")
status_filter = window.findChild(QComboBox, "statusFilterCombo")
priority_filter = window.findChild(QComboBox, "priorityFilterCombo")

history_button = window.findChild(QPushButton, "historyButton")

def get_status_color(status):
    colors = {
        "closed": "#4ade80",
        "in progress": "#fbbf24",
        "open": "#93c5fd"
    }

    return colors.get(status.lower(), "#e8eef8")

def on_history_clicked():
    history_dialog = loader.load(
        str(BASE_DIR / "history_dialog.ui"),
        window
    )
    close_button = history_dialog.findChild(
        QPushButton, "closeHistoryButton"
    )
    close_button.clicked.connect(history_dialog.reject)

    history_table = history_dialog.findChild(
    QTableWidget, "historyTableWidget"
    )

    header = history_table.horizontalHeader()

    header.setStretchLastSection(False)

    history_table.setColumnWidth(0, 85)
    history_table.setColumnWidth(2, 110)
    history_table.setColumnWidth(3, 110)
    history_table.setColumnWidth(4, 170)

    header.setSectionResizeMode(1, QHeaderView.Stretch)

    history = get_all_ticket_history()

    history_table.setRowCount(len(history))
    for row_index, entry in enumerate(history):
        history_table.setItem(
            row_index,
            0,
            QTableWidgetItem(str(entry["ticket_id"]))
        )
        history_table.setItem(
            row_index,
            1,
            QTableWidgetItem(str(entry["issue"]))
        )
        history_table.setItem(
            row_index,
            2,
            QTableWidgetItem(str(entry["old_status"]))
        )
        status_item = QTableWidgetItem(entry["new_status"])
        status_item.setForeground(
            QBrush(QColor(get_status_color(entry["new_status"])))
        )

        history_table.setItem(
            row_index,
            3,
            status_item
        )
        
        history_table.setItem(
            row_index,
            4,
            QTableWidgetItem(str(entry["changed_at"]))
        )
    history_dialog.exec()

def apply_filters(_text=None):
    query = search_input.text().strip().lower()
    selected_status = status_filter.currentText().lower()
    selected_priority = priority_filter.currentText().lower()

    for row in range(table.rowCount()):
        issue_item = table.item(row, 1)
        status_item = table.item(row, 3)
        priority_item = table.item(row, 2)
        
        if (
            issue_item is None
            or status_item is None
            or priority_item is None
        ):
            continue

        matches_issue = query in issue_item.text().lower()
        matches_status = (
            selected_status == "all status"
            or selected_status == status_item.text().lower()
        )
        matches_priority = (
            selected_priority == "all priorities"
            or selected_priority == priority_item.text().lower()
        )

        table.setRowHidden(row, not (matches_issue and matches_status and matches_priority))
    selected_row = table.currentRow()

    if selected_row >= 0 and table.isRowHidden(selected_row):
        table.clearSelection()
        on_ticket_selected()
   



def refresh_tickets():
    tickets = get_all_tickets()
    table.setRowCount(len(tickets))
    for row_index,ticket in enumerate(tickets):
        table.setItem(
            row_index,
            0,
            QTableWidgetItem(str(ticket["id"]))
        )
        table.setItem(
            row_index,
            1,
            QTableWidgetItem(str(ticket["issue"]))
        )
        table.setItem(
            row_index,
            2,
            QTableWidgetItem(str(ticket["priority"]))
        )
        status_item = QTableWidgetItem(str(ticket["status"]))
        status_item.setForeground(
            QBrush(QColor(get_status_color(ticket["status"])))
        )

        table.setItem(
            row_index,
            3,
            status_item
        )

refresh_tickets()
        


def on_ticket_selected():
    row = table.currentRow()
    if row < 0 or not table.selectedItems():
        update_button.setEnabled(False)
        id_label.setText("-")
        issue_label.setText("Select a ticket")
        priority_label.setText("-")
        status_label.setText("-")
        history_list.clear()
        return
    
    ticket_id = int(table.item(row,0).text())
    ticket = get_ticket_by_id(ticket_id)

    if ticket is None:
        update_button.setEnabled(False)
        return

    update_button.setEnabled(True)

    id_label.setText(str(ticket["id"]))
    issue_label.setText(ticket["issue"])
    priority_label.setText(ticket["priority"])
    status_label.setText(ticket["status"])

    status = ticket["status"]
    formatted_status = status.title()
    status_combo.setCurrentText(formatted_status)

    history = get_ticket_history(ticket_id)

    history_list.clear()
    if not history:
        history_list.addItem("No status changes yet")
    else:
        for entry in reversed(history):
            text = f'{entry["old_status"]} → {entry["new_status"]}\n{entry["changed_at"]}'
            history_list.addItem(text)

    history_list.scrollToTop()


def on_update_status():
    row = table.currentRow()
    if row < 0:
            return
    ticket_id = int(table.item(row,0).text())
    new_status = status_combo.currentText().lower()
    try:
        result = update_ticket_status_with_history(ticket_id, new_status)

    except sqlite3.Error as error:
        QMessageBox.critical(
            window,
            "Database Error",
            f"Failed to update ticket status:\n{error}"
        )
        return 
    if result == "updated":
        status_label.setText(new_status)
        status_cell = table.item(row, 3)
        status_cell.setText(new_status)
        
        status_cell.setForeground(
            QBrush(QColor(get_status_color(new_status)))
        )
        
        on_ticket_selected()
        apply_filters()
    elif result == "no_change":
        QMessageBox.information(
            window,
            "No Changes",
            "This ticket already has the selected status."
        )
        
                      

def on_new_ticket():
    dialog = loader.load(str(BASE_DIR / "new_ticket_dialog.ui"), window)

    cancel_button = dialog.findChild(QPushButton, "cancelButton")
    cancel_button.clicked.connect(dialog.reject)

    issue_input = dialog.findChild(QTextEdit, "ticketIssueInput")
    

    priority_combo = dialog.findChild(QComboBox, "ticketPriorityCombo")
   

    submit_button = dialog.findChild(QPushButton, "submitTicketButton")
    
    def on_submit_ticket():
        issue = issue_input.toPlainText().strip()
        if not issue:
            QMessageBox.warning(
                dialog,
                "Missing Issue",
                "Please describe the issue before creating a ticket."
            )
            return
        priority = priority_combo.currentText().lower()
   

        
        try:
            new_ticket_id = insert_ticket(issue, priority)

        except sqlite3.Error as error:
            QMessageBox.critical(
                dialog,
                "Database Error",
                f"Failed to create ticket:\n{error}"
            )
            return

        dialog.accept()
        

        
    submit_button.clicked.connect(on_submit_ticket)

    result = dialog.exec()

    if result == QDialog.DialogCode.Accepted:
        refresh_tickets()
        apply_filters()



table.itemSelectionChanged.connect(on_ticket_selected)
update_button.clicked.connect(on_update_status)
sidebar_new_button.clicked.connect(on_new_ticket)
header_new_button.clicked.connect(on_new_ticket)
search_input.textChanged.connect(apply_filters)
status_filter.currentTextChanged.connect(apply_filters)
priority_filter.currentTextChanged.connect(apply_filters)
history_button.clicked.connect(on_history_clicked)

window.show()

sys.exit(app.exec())