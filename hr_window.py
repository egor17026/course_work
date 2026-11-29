from PySide6.QtWidgets import QWidget, QTableWidgetItem, QTreeWidgetItem
from SalaryDB import CreateDatasource
from ui_hrwindow import Ui_HRWindow
from add_worker_window import AddWorkerWindow
from add_absence_window import AddAbsenceWindow

class HRWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_HRWindow()
        self.ui.setupUi(self)

        self.db = CreateDatasource()
        self.load_workers()

        self.ui.btn_add.clicked.connect(self.add_worker_click)
        self.ui.btn_fire.clicked.connect(self.fire_worker_click)
        self.ui.btn_vacation.clicked.connect(self.open_vacation)
        self.ui.btn_sick.clicked.connect(self.open_sick)
        self.ui.btn_search.clicked.connect(self.search_workers_click)

    def load_workers(self):
        workers = self.db.get_all_workers()

        self.ui.treeWidget.clear()
        self.ui.treeWidget.setHeaderLabels(["ID", "ФИО", "Должность", "Статус"])

        departments = {}

        for worker in workers:
            worker_id, last_name, first_name, middle_name, position, department, status = worker
            fio = f"{last_name} {first_name} {middle_name}"

            if department not in departments:
                departments[department] = []
            departments[department].append((worker_id, fio, position, status))

        for dept_name, workers_list in departments.items():
            dept_item = QTreeWidgetItem(self.ui.treeWidget)
            dept_item.setText(0, dept_name)
            dept_item.setExpanded(True)

            for w_id, fio, pos, stat in workers_list:
                worker_item = QTreeWidgetItem(dept_item)
                worker_item.setText(0, str(w_id))
                worker_item.setText(1, fio)
                worker_item.setText(2, pos)
                worker_item.setText(3, stat)

    def fire_worker_click(self):
        selected_item = self.ui.treeWidget.currentItem()
        if not selected_item or selected_item.childCount() > 0:
            print("Выберите работника, а не отдел!")
            return
        worker_id = int(selected_item.text(0))
        if self.db.request_fire_worker(worker_id):
            print(f"Запрос на увольнение - {worker_id} отправлен")
            self.load_workers()

    def open_vacation(self):
        selected_item = self.ui.treeWidget.currentItem()
        if not selected_item or selected_item.childCount() > 0:
            print("Выберите работника")
            return
        worker_id = int(selected_item.text(0))
        self.abs_win = AddAbsenceWindow(worker_id)
        self.abs_win.show()

    def open_sick(self):
        selected_item = self.ui.treeWidget.currentItem()
        if not selected_item or selected_item.childCount() > 0:
            print("Выберите работника")
            return
        worker_id = int(selected_item.text(0))
        self.abs_win = AddAbsenceWindow(worker_id)
        self.abs_win.show()

    def search_workers_click(self):
        text = self.ui.line_search.text()
        workers = self.db.search_workers(text)

        self.ui.treeWidget.clear()
        self.ui.treeWidget.setHeaderLabels(["ID", "ФИО", "Должность", "Статус"])

        for worker in workers:
            worker_id, last_name, first_name, middle_name, position, department, status = worker
            fio = f"{last_name} {first_name} {middle_name}"

            item = QTreeWidgetItem(self.ui.treeWidget)
            item.setText(0, str(worker_id))
            item.setText(1, fio)
            item.setText(2, str(position))
            item.setText(3, str(status))

    def add_worker_click(self):
        self.add_win = AddWorkerWindow()
        self.add_win.show()
