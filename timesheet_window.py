from PySide6.QtWidgets import QWidget, QMessageBox
from PySide6.QtGui import QStandardItemModel, QStandardItem  # <-- Импорт наверху!
from ui_timesheet import Ui_TimeSheet
from SalaryDB import CreateDatasource
import datetime

class TimesheetWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_TimeSheet()
        self.ui.setupUi(self)

        self.db = CreateDatasource()

        self.ui.combo_shift.addItem("Явка", "явка")
        self.ui.combo_shift.addItem("Отпуск", "отпуск")
        self.ui.combo_shift.addItem("Больничный", "больничный")
        self.ui.combo_shift.addItem("Прогул", "прогул")
        self.ui.combo_shift.setCurrentText("Явка")

        self.ui.line_date.setText(datetime.date.today().strftime("%Y-%m-%d"))
        self.ui.line_hours.setText("8")

        self.load_workers()

        self.ui.btn_save.clicked.connect(self.save_timesheet)

    def load_workers(self):
        self.ui.combo_worker.clear()

        model = QStandardItemModel()
        self.ui.combo_worker.setModel(model)

        workers = self.db.get_workers_for_combo()
        current_dept = None

        for dept_name, worker_id, last_name, first_name, middle_name in workers:
            dept_name = dept_name if dept_name else "Без отдела"

            if dept_name != current_dept:
                header_item = QStandardItem(f" {dept_name}")
                header_item.setEnabled(False)
                header_item.setSelectable(False)
                model.appendRow(header_item)
                current_dept = dept_name

            fio = f"{last_name} {first_name} {middle_name}"
            worker_item = QStandardItem(f"    {fio}")
            worker_item.setData(worker_id, role=32) # 32 = Qt.UserRole
            model.appendRow(worker_item)

    def save_timesheet(self):
        current_index = self.ui.combo_worker.currentIndex()
        item = self.ui.combo_worker.model().itemFromIndex(current_index)

        if item is None or not item.isEnabled():
            QMessageBox.warning(self, "Ошибка", "Выберите конкретного работника, а не отдел!")
            return

        worker_id = item.data(role=32)
        work_date = self.ui.line_date.text()
        shift_type = self.ui.combo_shift.currentData()
        hours_worked = self.ui.line_hours.text()

        if not work_date or not hours_worked:
            QMessageBox.warning(self, "Ошибка", "Заполните дату и часы!")
            return

        if self.db.add_timesheet(worker_id, work_date, shift_type, hours_worked):
            QMessageBox.information(self, "Успех", "Смена зафиксирована!")
            self.close()
        else:
            QMessageBox.warning(self, "Ошибка", "Не удалось сохранить.")
