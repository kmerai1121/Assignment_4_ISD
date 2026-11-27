"""About dialog for Yarrow-Mullein Bank"""

from PySide6.QtCore import Qt

from Pyside6.QtWidgets import(QDialog,
                              QVBoxLayout,
                              QLabel,
                              QPushButton,
                              QHBoxLayout)

class AboutDialog(QDialog):
    """Display application and developer information"""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("About Yarrow-Mullein Bank")
        self.setFixedSize(400, 230)

        main_layout = QVBoxLayout(self)
        title_layout = QLabel("Yarrow-Mullein Bank")
        title_label.setAlignment(Qt.AlignmentFlang.AlignCentre)
        title_label.setStyleSheet(
            "font-size: 20px;"
            "font-weight: bold;"
            "color: #24476b;"
        )

        app_label = QLabel("Client Services Application\n"
                           "Version 1.0.0")

        app_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        developer_label = QLabel(
            "Developed by: Kavya Merai\n"
            "College wmail: kmerai@rrc.ca"
        )
        developer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        close_button = QPushButton("Close")
        close_button.clicked.connect(self.accept)

        button_layout = QHBoxLayout()

        button_layout.addStretch()

        button_layout.addWidget(close_button)

        main_layout.addWidget(title_layout)

        main_layout.addWidget(app_label)

        main_layout.addStretch()

        main_layout.addLayout(button_layout)