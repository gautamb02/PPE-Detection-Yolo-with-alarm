import cv2
import numpy as np
from PyQt5.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QSlider,
    QCheckBox,
    QPushButton,
)
from PyQt5.QtCore import QThread, pyqtSignal, Qt, pyqtSlot,QTimer,QUrl
from PyQt5.QtGui import QImage, QPixmap
from services.config import Configuration
from services.helper import run_yolo_detection
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent,QSound


class YoloConfig:
    def __init__(self):
        self.yoloRunning = False
        self.checkbox_states = {
            "boots": False,
            "gloves": False,
            "hardhat": False,
            "no_boots": False,
            "no_gloves": False,
            "no_hardhat": False,
            "no_vest": False,
            "person": True,
            "vest": False,
        }

    def toggleYolo(self):
        self.yoloRunning = not self.yoloRunning


y = YoloConfig()


class VideoCaptureThread(QThread):
    frame_captured = pyqtSignal(np.ndarray)
    detection_status = pyqtSignal(bool)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.cap = cv2.VideoCapture(0)
        self.running = True
        self.brightness = 50  # Initialize brightness value

    def run(self):
        while self.running:
            ret, frame = self.cap.read()
            if ret:
                # Adjust brightness
                frame = self.adjust_brightness(frame, self.brightness)
                if y.yoloRunning:
                    frame, res = run_yolo_detection(frame, y.checkbox_states)
                    self.detection_status.emit(res)
                    self.frame_captured.emit(frame)
                else:
                    self.frame_captured.emit(frame)

    def stop(self):
        self.running = False
        self.wait()

    def adjust_brightness(self, frame, brightness):
        # Adjust brightness
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        h, s, v = cv2.split(hsv)
        v = cv2.add(v, brightness - 50)
        v = np.clip(v, 0, 255)
        hsv = cv2.merge((h, s, v))
        frame = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
        return frame

    def set_brightness(self, brightness):
        self.brightness = brightness


class RightLayout(QVBoxLayout):
    button_clicked = pyqtSignal()
    detect_objects_signal = pyqtSignal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.brightness_value = 50  # Initialize the brightness_value attribute
        self.initUI()

    def initUI(self):
        self.status_label = QLabel("OK")
        self.status_label.setFixedWidth(100)
        self.status_label.setStyleSheet(
            f"""
            background-color: {Configuration.primary_green};
            color: white;
            padding: 10px;
            border-radius: 5px;
            font-weight: bold;
            width: 100px;
            """
        )

        brightness_label = QLabel("Brightness")
        brightness_label.setStyleSheet(
            f"""
            font-weight: 700;
            margin-bottom: -5px;
        """
        )
        self.brightness_slider = QSlider(Qt.Horizontal)
        self.brightness_slider.setMinimum(0)
        self.brightness_slider.setMaximum(100)
        self.brightness_slider.setValue(self.brightness_value)
        self.brightness_slider.valueChanged.connect(self.update_brightness_value)
        self.brightness_slider.setStyleSheet(
            f"""
            QSlider::groove:horizontal {{
                background-color: transparent;
                height: 10px;
                border-radius: 5px;
                border: 1px solid #333;
            }}

            QSlider::handle:horizontal {{
                background-color: {Configuration.primary_blue};
                border: 1px solid transparent;
                width: 20px;
                height: 20px;
                border-radius: 10px;
                margin: -5px 0;
            }}
            """
        )

        objects_label = QLabel("Objects")
        checkbox_layout = QHBoxLayout()
        self.check_box_1 = QCheckBox("Vest")
        self.check_box_2 = QCheckBox("Helmet")
        # self.check_box_3 = QCheckBox("Gloves")
        self.check_box_4 = QCheckBox("Boots")

        self.check_box_1.stateChanged.connect(self.update_checkbox_state)
        self.check_box_2.stateChanged.connect(self.update_checkbox_state)
        # self.check_box_3.stateChanged.connect(self.update_checkbox_state)
        self.check_box_4.stateChanged.connect(self.update_checkbox_state)

        checkbox_layout.addWidget(self.check_box_1)
        checkbox_layout.addWidget(self.check_box_2)
        # checkbox_layout.addWidget(self.check_box_3)
        checkbox_layout.addWidget(self.check_box_4)

        self.button = QPushButton()
        self.button.clicked.connect(self.detectObjectButtonClicked)

        self.button.setText("Start Detecting")
        background_color = (
            Configuration.primary_red if y.yoloRunning else Configuration.primary_green
        )
        self.button.setStyleSheet(
            f"""
            background-color: {background_color};
            color: white;
            margin: 20px;
            padding: 10px;
            border-radius: 5px;
            font-weight: bold;
            """
        )

        self.addWidget(self.status_label)
        self.addWidget(brightness_label)
        self.addWidget(self.brightness_slider)
        self.addWidget(objects_label)
        self.addLayout(checkbox_layout)
        self.addWidget(self.button)

        self.setSpacing(20)
        self.setAlignment(Qt.AlignTop)

    def update_brightness_value(self, value):
        self.brightness_value = value
        self.detect_objects_signal.emit({"brightness": self.brightness_value})
        print(f"Brightness value: {self.brightness_value}")

    def detectObjectButtonClicked(self):
        print("Button Clicked")
        y.toggleYolo()
        if y.yoloRunning:
            self.button.setText("Stop Detecting")
            self.button.setStyleSheet(
                f"""
                background-color: {Configuration.primary_red};
                color: white;
                margin: 20px;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
                """
            )
        else:
            self.status_label.setText("OK")
            self.status_label.setStyleSheet(
                f"""
            background-color: {Configuration.primary_green};
            color: white;
            margin: 20px;
            padding: 10px;
            border-radius: 5px;
            font-weight: bold;
            """
            )
            self.button.setText("Start Detecting")
            self.button.setStyleSheet(
                f"""
                background-color: {Configuration.primary_green};
                color: white;
                margin: 20px;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
                """
            )

    def update_checkbox_state(self):
        y.checkbox_states["no_vest"] = self.check_box_1.isChecked()
        y.checkbox_states["vest"] = self.check_box_1.isChecked()
        y.checkbox_states["hardhat"] = self.check_box_2.isChecked()
        y.checkbox_states["no_hardhat"] = self.check_box_2.isChecked()
        # y.checkbox_states["gloves"] = self.check_box_3.isChecked()
        # y.checkbox_states["no_gloves"] = self.check_box_3.isChecked()
        y.checkbox_states["boots"] = self.check_box_4.isChecked()
        y.checkbox_states["no_boots"] = self.check_box_4.isChecked()
        print(f"Checkbox states: {y.checkbox_states}")


class ContentWidget(QWidget):
    def __init__(self, parent=None,config = None):
        super().__init__(parent)
        self.config = config
        self.initUI()
        self.yolo_thread = None
        self.startYolo = False
        self.video_capture_thread = VideoCaptureThread(self)
        self.video_capture_thread.frame_captured.connect(self.display_frame)
        self.video_capture_thread.detection_status.connect(self.update_status_label)
        self.right_layout.detect_objects_signal.connect(
            self.update_brightness_value
        )  # Connect signal to slot
        self.video_capture_thread.start()

        self.not_ok_timer = QTimer(self)
        self.not_ok_timer.timeout.connect(self.trigger_alarm)
        self.not_ok_timer.setSingleShot(True)

        self.alarm_player = QMediaPlayer()
        self.alarm_sound = QMediaContent(QUrl.fromLocalFile("alarm.wav"))
        self.alarm_player.setMedia(self.alarm_sound)

    def toggleYolo(self):
        self.startYolo = not self.startYolo

    def initUI(self):
        main_layout = QHBoxLayout()
        self.setLayout(main_layout)

        left_widget = QWidget()
        left_widget.setFixedHeight(int(0.7*self.config.app_height))
        left_layout = QVBoxLayout()
        left_widget.setLayout(left_layout)

        self.video_label = QLabel()
        left_layout.addWidget(self.video_label)

        right_widget = QWidget()
        right_widget.setFixedHeight(int(0.7*self.config.app_height))
        right_widget.setContentsMargins(20, 50, 20, 50)
        right_widget.setStyleSheet(
            f"""
            background-color: {Configuration.cardbg_primary};
            border-radius: 20px;
        """
        )

        self.right_layout = RightLayout()
        right_widget.setLayout(self.right_layout)

        main_layout.addWidget(left_widget, 7)
        main_layout.addWidget(right_widget, 3)

        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(10)

    @pyqtSlot(np.ndarray)
    def display_frame(self, frame):
        _w =  self.config.app_width
        _h =  self.config.app_height
        rgbImage = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, ch = rgbImage.shape
        bytesPerLine = ch * w
        convertToQtFormat = QImage(
            rgbImage.data, w, h, bytesPerLine, QImage.Format_RGB888
        )
        p = convertToQtFormat.scaled(int(0.8*_w), int(0.7*_h), Qt.KeepAspectRatio)
        self.video_label.setPixmap(QPixmap.fromImage(p))

    @pyqtSlot(bool)
    def update_status_label(self, status):
        if status:
            self.right_layout.status_label.setText("OK")
            self.right_layout.status_label.setStyleSheet(
                f"""
                background-color: {Configuration.primary_green};
                color: white;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
                width: 100px;
                """
            )
            # Stop the timer if status becomes OK
            self.not_ok_timer.stop()
            # Stop the alarm sound if it's playing
            self.alarm_player.stop()
        else:
            self.right_layout.status_label.setText("NOT OK")
            self.right_layout.status_label.setStyleSheet(
                f"""
                background-color: {Configuration.primary_red};
                color: white;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
                width: 100px;
                """
            )
            # Start the timer when status becomes NOT OK
            if not self.not_ok_timer.isActive():
                self.not_ok_timer.start(2000)  # 2000 milliseconds = 2 seconds

    def trigger_alarm(self):
        print("ALARM: Status has been NOT OK for 2 seconds!")
        # Play the alarm sound
        self.alarm_player.play()

    def closeEvent(self, event):
        if self.yolo_thread and self.yolo_thread.isRunning():
            self.yolo_thread.stop()
            self.yolo_thread.wait()
        if self.video_capture_thread.isRunning():
            self.video_capture_thread.stop()
        # Stop the alarm sound if it's playing
        self.alarm_player.stop()
        event.accept()

    @pyqtSlot(dict)
    def update_brightness_value(self, values):
        brightness = values.get("brightness", 50)
        self.video_capture_thread.set_brightness(brightness)

    
