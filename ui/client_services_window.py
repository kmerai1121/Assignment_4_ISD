"""Defines the ClientServicesWindow class."""

from PySide6.QtCore import Qt

from PySide6.QtWidgets import QTableWidgetItem

from ui.base.main_window import MainWindow

from ui.client_transaction_dialog import ClientTransactionDialog

from ui.about_dialog import AboutDialog

from models.account_status import AccountStatus

from models.bank_account import BankAccount

class ClientServicesWindow(MainWindow):
    """Main window for searching bank clients"""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Yarrow-Mullein Bank :: Client Services")

        self.exit_action = self._exit_action
        self.clear_action = self._clear_action
        self._about_action = self._about_action 

        self.client_number_line_edit = (self._client_number_line_edit)
        self.search_button = self._search_button
        self.search_error_label = self._search_error_label
        self.name_label = self._name_label
        self.email_label = self._email_label
        self.account_label = self._account_label

### Load Client information 

        self.clients = self.load_client_data()

### Initialize the window

        self.initialize_widgets() 

### Menu action connection 
        self.exit_action.triggered.connect(self.close)

        self.clear_action.triggered.connect(self.clear_form)

        self.about_action.triggered.connect(self.show_about_dialog)

### Connect search 

        self.search_button.clicked.connect(self.search_client)
        self.client_number_line_edit.textChanged.connect(self.client_number_changed)

### Connect account table double - click

        self.account_table.cellDoubleClicked.connect(
            self.account_row_double_clicked
        )