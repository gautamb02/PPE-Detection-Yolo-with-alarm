# from PyQt5.QtWidgets import QVBoxLayout, QLabel, QSlider, QCheckBox, QPushButton, QHBoxLayout
# from PyQt5.QtGui import QColor
# from PyQt5.QtCore import Qt, pyqtSignal
# from services.config import Configuration

# class RightLayout(QVBoxLayout):
    
#     button_clicked = pyqtSignal()  
#     detect_objects_signal = pyqtSignal(dict)  

#     def __init__(self, parent=None):
#         super().__init__(parent)
#         self.brightness_value = 50  # Initialize the brightness_value attribute
#         self.checkbox_states = {}   # Initialize the dictionary to store checkbox states
#         self.initUI()

#     def initUI(self):
#         # Label with bgcolor to switch between "OK" and "NOT OK"
#         self.status_label = QLabel("OK")
#         self.status_label.setFixedWidth(100)
#         self.status_label.setStyleSheet(
#             f"""
#             background-color: {Configuration.primary_green};
#             color: white;
#             padding: 10px;
#             border-radius: 5px;
#             font-weight: bold;
#             width: 100px;
#             """
#         )

#         # Brightness label and slider
#         brightness_label = QLabel("Brightness")
#         brightness_label.setStyleSheet(f"""
#             font-weight: 700;
#             margin-bottom: -5px;
#         """)
#         self.brightness_slider = QSlider(Qt.Horizontal)
#         self.brightness_slider.setMinimum(15)
#         self.brightness_slider.setMaximum(100)
#         self.brightness_slider.setValue(self.brightness_value)
#         self.brightness_slider.valueChanged.connect(self.update_brightness_value)
#         self.brightness_slider.setStyleSheet(
#             f"""
#             QSlider::groove:horizontal {{
#                 background-color: transparent;
#                 height: 10px;
#                 border-radius: 5px;
#                 border: 1px solid #333;
#             }}

#             QSlider::handle:horizontal {{
#                 background-color: {Configuration.primary_blue};
#                 border: 1px solid transparent;
#                 width: 20px;
#                 height: 20px;
#                 border-radius: 10px;
#                 margin: -5px 0;
#             }}
#             """
#         )

#         # Checkboxes
#         objects_label = QLabel("Objects")
#         checkbox_layout = QHBoxLayout()
#         self.check_box_1 = QCheckBox("Vest")
#         self.check_box_2 = QCheckBox("Helmet")
#         self.check_box_3 = QCheckBox("Gloves")
#         self.check_box_4 = QCheckBox("Boots")
        
#         # Connect checkboxes to the state change handler
#         self.check_box_1.stateChanged.connect(self.update_checkbox_state)
#         self.check_box_2.stateChanged.connect(self.update_checkbox_state)
#         self.check_box_3.stateChanged.connect(self.update_checkbox_state)
#         self.check_box_4.stateChanged.connect(self.update_checkbox_state)

#         checkbox_layout.addWidget(self.check_box_1)
#         checkbox_layout.addWidget(self.check_box_2)
#         checkbox_layout.addWidget(self.check_box_3)
#         checkbox_layout.addWidget(self.check_box_4)

#         # Button
#         self.button = QPushButton("Detect Objects")
#         self.button.clicked.connect(self.detectObjectButtonClicked)
#         self.button.setStyleSheet(
#             f"""
#             background-color: {Configuration.primary_green};
#             color: white;
#             margin: 20px;
#             padding: 10px;
#             border-radius: 5px;
#             font-weight: bold;
#             """
#         )

#         # Add widgets to the layout
#         self.addWidget(self.status_label)
#         self.addWidget(brightness_label)
#         self.addWidget(self.brightness_slider)
#         self.addWidget(objects_label)
#         self.addLayout(checkbox_layout)
#         self.addWidget(self.button)

#         # Set spacing and alignment
#         self.setSpacing(20)
#         self.setAlignment(Qt.AlignTop)

#     def update_brightness_value(self, value):
#         self.brightness_value = value
#         print(f"Brightness value: {self.brightness_value}")

#     def detectObjectButtonClicked(self):
#         print("Button Clicked")
#         self.detect_objects_signal.emit(self.checkbox_states)

#     def update_checkbox_state(self):
#         # Update the dictionary with the state of each checkbox
#         self.checkbox_states['Vest'] = self.check_box_1.isChecked()
#         self.checkbox_states['Helmet'] = self.check_box_2.isChecked()
#         self.checkbox_states['Gloves'] = self.check_box_3.isChecked()
#         self.checkbox_states['Boots'] = self.check_box_4.isChecked()
#         print(f"Checkbox states: {self.checkbox_states}")
