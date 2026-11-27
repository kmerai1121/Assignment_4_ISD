"""Defines the ClientTransactionDialog class."""

from decimal import Decimal, InvalidOperation

from PySide6.QtWidgets import(
    QMessageBox
)

from ui.base.transaction_dialog import TransactionDialog
from models.account_status import AccountStatus
from models.transaction_type import TransactionType

class ClientTransactionDialog(TransactionDialog):
    """Dialog process transactions for a bank account"""
    def __init__(self, account):
        super().__init__()
        self.account = account


        self.account_number_label = (
            self._account_number_label
        )

        self._current_balance_label = (
            self._current_balance_label
        )

        self.transaction_type_combobox = (
            self._transaction_type_combobox
        )

        self._amount_line_edit = (
            self._amount_line_edit
        )

        self._transaction_error_label = (self._transaction_error_label)

        self.process_transaction_button = (self._process_transaction_button)

        self.setWindowTitle("Yarrow-Mullein Bank :: Account Transaction")

        self.initialize_widgets()

        self.process_transaction_button.clicked.connect(self.process_transaction_button)

    def initialize_widgets(self) -> None:
        """Initialize all transaction widgets"""
        self.account_number_label.setText(self.account.account_number)

        self.current_balance_label.setText(f"${self.account.balance:,.2f}")

        self.transaction_type_combobox.setCurrentIndex(-1)

        self.amount_line_edit.clear()

        self.transaction_error_label.clear()

        self.transaction_type_combobox.setFocus()

    def process_transaction(self) -> None:
        """Validate and process a transaction"""

### Check if transaction type was selected or not.
        
        if self.transaction_type_combobox.currentIndex() == -1:
            self.transaction_error_label.setText("Please choose a transaction type !")
            return

### Validate transaction amount

        try:
            amount = Decimal(self.amount_line_edit.text().strip())

            amount = amount.quantize(Decimal("0.01"))

            if not amount.is_finite() or amount <= 0:
                raise InvalidOperation

        except (InvalidOperation, ValueError):

            self._transaction_error_label.setText("Please enter a valid amount")
            return

###Clear all the previous errors if any

        self._transaction_error_label.clear()
        transaction_name = (self.transaction_type_combobox.currentText())

        message_box = QMessageBox(self)
        message_box.setWindowTitle("Process Transaction")

        message_box.setIcon(QMessageBox.Icon.Question)

        message_box.setText(f"{transaction_name} ${amount:,.2f}\n"
                            "Complete this transaction")

        message_box.setStandardButtons(
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No
            | QMessageBox.standardButtons.Cancel
        )

        message_box.setDefaultButton(
            QMessageBox.StandardButton.Cancel
        )

        response = message_box.exec()

### If cancel is selected. Keep the dislog open

        if response == QMessageBox.StandardButton.Cancel:
            return

### If NO is selected, close the status with 0

        if response == QMessageBox.StandardButton.No:
            self.done(0)
            return

        try:
            if transaction_name == TransactionType.DEPOSIT.value:
                self.account.deposit(amount)

            elif transaction_name == TransactionType.WITHDRAW.value:
                self.account.withdraw(amount)

            else:
                raise ValueError("Unknown transactionn type")

            ###Update balance
            self.current_balance_label.setText(f"${self.account.balance:,.2f}")

            self.done(0)

        except Exception:
            QMessageBox.critical(
                self,
                "Transaction Error!",
                "An error occurred while processing the transaction"
            )

            self.done(1)