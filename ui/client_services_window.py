"""Defines the ClientServicesWindow class."""

__author__ = "Kavya Merai"
__version__ = "1.0.0"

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

        # Connect instructor-provided menu actions and widgets
        self.exit_action = self._exit_action
        self.clear_action = self._clear_action
        self.about_action = self._about_action

        self.client_number_line_edit = self._client_number_line_edit
        self.search_button = self._search_button
        self.search_error_label = self._search_error_label
        self.name_label = self._name_label
        self.email_label = self._email_label
        self.account_table = self._account_table

        # Load client information
        self.clients = self.load_client_data()

        # Initialize the window
        self.initialize_widgets()

        # Connect menu actions
        self.exit_action.triggered.connect(self.close)
        self.clear_action.triggered.connect(self.clear_form)
        self.about_action.triggered.connect(self.show_about_dialog)

        # Connect search
        self.search_button.clicked.connect(self.search_client)
        self.client_number_line_edit.textChanged.connect(
            self.client_number_changed
        )

        # Connect account table double-click
        self.account_table.cellDoubleClicked.connect(
            self.account_row_double_clicked
        )


    
    def load_client_data(self) -> list:
        """Return sample client and account information."""

        return [
            [
                "1001",
                "Ava",
                "Thompson",
                "ava.thompson@example.com",
                [
                    [
                        "700001",
                        "1001",
                        "2450.75",
                        str(AccountStatus.ACTIVE.value)
                    ],
                    [
                        "700002",
                        "1001",
                        "800.00",
                        str(AccountStatus.INACTIVE.value)
                    ]
                ]
            ],
            [
                "1002",
                "Liam",
                "Anderson",
                "liam.anderson@example.com",
                [
                    [
                        "700003",
                        "1002",
                        "5320.40",
                        str(AccountStatus.ACTIVE.value)
                    ]
                ]
            ],
            [
                "1003",
                "Olivia",
                "Martin",
                "olivia.martin@example.com",
                [
                    [
                        "700004",
                        "1003",
                        "1200.00",
                        str(AccountStatus.ACTIVE.value)
                    ],
                    [
                        "700005",
                        "1003",
                        "0.00",
                        str(AccountStatus.CLOSED.value)
                    ]
                ]
            ],
            [
                "1004",
                "Noah",
                "Wilson",
                "noah.wilson@example.com",
                [
                    [
                        "700006",
                        "1004",
                        "975.25",
                        str(AccountStatus.ACTIVE.value)
                    ]
                ]
            ]
        ]

    
    def initialize_widgets(self) -> None:
        """Set the main window to its initial state."""

        self.name_label.clear()

        self.email_label.clear()

        self.search_error_label.clear()

        self.search_error_label.hide()

        self.search_button.setEnabled(True)

        self.account_table.setRowCount(0)

        self.client_number_line_edit.clear()

        self.search_button.setDefault(True)

        self.client_number_line_edit.setFocus()

    def client_number_changed(self, _text: str) -> None:
        """Reset the search results when the client number changes."""

        self.name_label.clear()

        self.email_label.clear()

        self.search_error_label.clear()

        self.search_error_label.hide()

        self.search_button.setEnabled(True)

        self.account_table.setRowCount(0)

        self.client_number_line_edit.setFocus()

    def search_client(self) -> None:
        """Search for a client using the entered client number."""

        client_number = (
            self.client_number_line_edit.text().strip()
        )

        self.client_number_line_edit.setFocus()

        self.client_number_line_edit.selectAll()

        # Search for the client.

        client = None

        for client_data in self.clients:

            if client_data[0] == client_number:

                client = client_data

                break

        # Display an error if the client does not exist.

        if client is None:

            self.search_error_label.setText(
                "Client not found"
            )

            self.search_error_label.show()

            return

        # Display client information.

        self.search_error_label.clear()

        self.search_error_label.hide()

        self.search_button.setEnabled(False)

        self.name_label.setText(
            f"{client[1]} {client[2]}"
        )

        self.email_label.setText(
            client[3]
        )

        # Clear previous account rows.

        self.account_table.setRowCount(0)

        # Display all client accounts.

        for account_data in client[4]:

            account = BankAccount(

                account_data[0],

                account_data[1],

                account_data[2],

                AccountStatus(int(account_data[3]))

            )

            row = self.account_table.rowCount()

            self.account_table.insertRow(row)

            # Account number column.

            account_number_item = QTableWidgetItem(
                account.account_number
            )

            account_number_item.setTextAlignment(
                Qt.AlignmentFlag.AlignLeft
                | Qt.AlignmentFlag.AlignVCenter
            )

            # Store the actual account object in the table.

            account_number_item.setData(
                Qt.ItemDataRole.UserRole,
                account
            )

            # Account balance column.

            balance_item = QTableWidgetItem(
                f"${account.balance:,.2f}"
            )

            balance_item.setTextAlignment(
                Qt.AlignmentFlag.AlignRight
                | Qt.AlignmentFlag.AlignVCenter
            )

            # Account status column.

            status_item = QTableWidgetItem(
                account.status.name
            )

            status_item.setTextAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            # Insert all three columns.

            self.account_table.setItem(
                row,
                0,
                account_number_item
            )

            self.account_table.setItem(
                row,
                1,
                balance_item
            )

            self.account_table.setItem(
                row,
                2,
                status_item
            )

    def account_row_double_clicked(
        self,
        row: int,
        _column: int
    ) -> None:
        """Open a transaction dialog for an active account."""

        account_item = self.account_table.item(
            row,
            0
        )

        if account_item is None:

            return

        account = account_item.data(
            Qt.ItemDataRole.UserRole
        )

        # Only active accounts can be processed.

        if account.status != AccountStatus.ACTIVE:

            return

        # Open transaction dialog.

        dialog = ClientTransactionDialog(account)

        dialog_result = dialog.exec()

        # Update balance if the dialog returns status 0.

        if dialog_result == 0:

            balance_item = self.account_table.item(
                row,
                1
            )

            balance_item.setText(
                f"${account.balance:,.2f}"
            )

    def clear_form(self) -> None:
        """Clear all information and restore the initial state."""

        self.initialize_widgets()

    def show_about_dialog(self) -> None:
        """Display the About dialog."""

        about_dialog = AboutDialog()

        about_dialog.exec()