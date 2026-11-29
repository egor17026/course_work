# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'hrwindow.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHeaderView, QLineEdit, QPushButton,
    QSizePolicy, QTreeWidget, QTreeWidgetItem, QWidget)

class Ui_HRWindow(object):
    def setupUi(self, HRWindow):
        if not HRWindow.objectName():
            HRWindow.setObjectName(u"HRWindow")
        HRWindow.resize(925, 525)
        self.btn_add = QPushButton(HRWindow)
        self.btn_add.setObjectName(u"btn_add")
        self.btn_add.setGeometry(QRect(642, 80, 151, 36))
        self.btn_fire = QPushButton(HRWindow)
        self.btn_fire.setObjectName(u"btn_fire")
        self.btn_fire.setGeometry(QRect(810, 80, 103, 36))
        self.btn_sick = QPushButton(HRWindow)
        self.btn_sick.setObjectName(u"btn_sick")
        self.btn_sick.setGeometry(QRect(462, 80, 171, 36))
        self.btn_vacation = QPushButton(HRWindow)
        self.btn_vacation.setObjectName(u"btn_vacation")
        self.btn_vacation.setGeometry(QRect(290, 80, 171, 36))
        self.line_search = QLineEdit(HRWindow)
        self.line_search.setObjectName(u"line_search")
        self.line_search.setGeometry(QRect(10, 80, 271, 36))
        self.btn_search = QPushButton(HRWindow)
        self.btn_search.setObjectName(u"btn_search")
        self.btn_search.setGeometry(QRect(10, 40, 103, 36))
        self.treeWidget = QTreeWidget(HRWindow)
        __qtreewidgetitem = QTreeWidgetItem()
        __qtreewidgetitem.setText(0, u"1")
        self.treeWidget.setHeaderItem(__qtreewidgetitem)
        self.treeWidget.setObjectName(u"treeWidget")
        self.treeWidget.setGeometry(QRect(0, 120, 931, 411))

        self.retranslateUi(HRWindow)

        QMetaObject.connectSlotsByName(HRWindow)
    # setupUi

    def retranslateUi(self, HRWindow):
        HRWindow.setWindowTitle(QCoreApplication.translate("HRWindow", u"HRWindow", None))
        self.btn_add.setText(QCoreApplication.translate("HRWindow", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0440\u0430\u0431\u043e\u0442\u043d\u0438\u043a\u0430", None))
        self.btn_fire.setText(QCoreApplication.translate("HRWindow", u"\u0423\u0432\u043e\u043b\u0438\u0442\u044c", None))
        self.btn_sick.setText(QCoreApplication.translate("HRWindow", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044c \u0431\u043e\u043b\u044c\u043d\u0438\u0447\u043d\u044b\u0439", None))
        self.btn_vacation.setText(QCoreApplication.translate("HRWindow", u"\u041e\u0444\u043e\u0440\u043c\u0438\u0442\u044c \u043e\u0442\u043f\u0443\u0441\u043a", None))
        self.btn_search.setText(QCoreApplication.translate("HRWindow", u"\u041f\u043e\u0438\u0441\u043a", None))
    # retranslateUi

