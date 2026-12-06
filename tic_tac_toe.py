import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QGridLayout
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon
from typing import cast

class TicTacToe(QWidget): 
    def __init__(self):
        super().__init__()

        self.current_player = "X"

        #window-management
        self.setWindowTitle('tic tac toe')           
        self.resize(350, 206) #376, 318


        self.grid_layout = QGridLayout()

        #label-line
        self.show_label = QLabel(f"{self.current_player}'s turn")
        self.show_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.grid_layout.addWidget(self.show_label, 0, 0, 1, 3)
        

        for i in range(1, 4):
            for j in range (0, 3):
                btn = QPushButton('-')
                btn.clicked.connect(self.button_clicked)
                self.grid_layout.addWidget(btn, i, j)

        self.reset = QPushButton('reset board')
        self.grid_layout.addWidget(self.reset, 4, 0, 1, 3)
        self.reset.clicked.connect(self.click_reset)

        #if extra space is present it is used to manage which row will get to stretch to take that space and which
        #row isn't allowed to stretch
        '''self.grid_layout.setRowStretch(0, 1)
        self.grid_layout.setRowStretch(1, 0)
        self.grid_layout.setRowStretch(2, 0)
        self.grid_layout.setRowStretch(3, 0)'''     


        master_style = '''
        QWidget {
            font-family: 'Segoe UI', Arial, sans-serif;  }

        QLabel {
            background-color: #1a2635;
            font-size: 20px;
            font-weight: bold;
            border-radius: 6px;
            border: 1px solid #2c3e50;
            min-height: 45px;
            color: #ffffff;   }
        
        QPushButton {
            background-color: #1a2635;
            font-size: 20px;
            font-weight: bold;
            border-radius: 6px;
            border: 1px solid #2c3e50;
            min-height: 45px;
            color: #ffffff;   }

        QPushButton:disabled {
            background-color: #27394f;    }
        
        QPushButton[player="X"] {
            color: #fc0307;     }
        
        QPushButton[player="O"] {
            color: #0b03fc;     }                 
        '''
        self.setStyleSheet(master_style)
        self.setLayout(self.grid_layout)


    def click_reset(self):
        for i in range(1, 4):
            for j in range(0, 3):
                layout_item = self.grid_layout.itemAtPosition(i, j)

                if layout_item is not None:
                    btn = layout_item.widget()
                    if isinstance(btn, QPushButton):
                        
                        btn.setText('-')                    #the code works here, typechecker is just notworking properly inside ide
                                                            #the isinstance() in if statement always guarantess that it is actually a 
                        btn.setProperty("player", "")       #qpushbutton and nothing else, so app won't break, same for button_clicked
                        btn.style().unpolish(btn)           # type: ignore
                        btn.style().polish(btn)             # type: ignore
                                                #first we assign property player to btn so that we can use last 2 blocks of our qss
                        btn.setEnabled(True)    #then unpolish qss from the button, then polish it with new qss properties, then enable
        self.current_player = 'X'
        self.show_label.setText(f"{self.current_player}'s turn")

    def check_win(self):
            for row in range(1, 4):
                if self.get_btn_text(row, 0) == self.get_btn_text(row, 1) == self.get_btn_text(row, 2) != '-':
                    return True
            for col in range(0, 3):
                if self.get_btn_text(1, col) == self.get_btn_text(2, col) == self.get_btn_text(3, col) != '-':
                    return True
            if self.get_btn_text(1, 0) == self.get_btn_text(2, 1) == self.get_btn_text(3, 2) != '-':
                    return True
            if self.get_btn_text(1, 2) == self.get_btn_text(2, 1) == self.get_btn_text(3, 0) != '-':
                    return True
            
            return False

    def check_draw(self):
        for i in range(1, 4): 
            for j in range (0, 3):
                layout_item = self.grid_layout.itemAtPosition(i, j)

                if layout_item is not None:
                    btn = layout_item.widget()

                    if isinstance(btn, QPushButton):
                        if btn.text() == '-':
                            return False
        return True

    def get_btn_text(self, row, col):
        layout_item = self.grid_layout.itemAtPosition(row, col)
        if layout_item is not None:
            widget = layout_item.widget()
            if isinstance (widget, QPushButton):
                return widget.text()

        return '-'

    def button_clicked(self):
        button = self.sender()             #sender() doesn't know what type of object it will be returned, but we can
        if isinstance (button, QPushButton):    #check if sender is returning qpushbutton and then continue this code
            button.setText(f'{self.current_player}')

            button.setProperty("player", self.current_player)

            button.style().unpolish(button)         # type: ignore
            button.style().polish(button)           # type: ignore

            button.setEnabled(False)

            if self.check_win() :
                self.show_label.setText(f'{self.current_player} wins')
                self.disable_butns()
                return
            if self.check_draw() :
                self.show_label.setText('draw!')
                self.disable_butns()
                return
            self.player_switch()

    def player_switch(self):
        if self.current_player == 'X':
            self.current_player = 'O'
        else:
            self.current_player = 'X'
        self.show_label.setText(f"{self.current_player}'s turn")

    def disable_butns(self):
        for i in range(1, 4):
            for j in range(0, 3):
                layout_item = self.grid_layout.itemAtPosition(i, j)     #itematposition just returns the entire box of geometry,
                if layout_item is not None :                #alignment instruction and the acutal button itself, it doesn't return button
                    btn = layout_item.widget()              #doing .widget() on a value given by itematposition actually pulls out the
                    if isinstance(btn, QPushButton):        #widget and assigns it to a var 
                        btn.setEnabled(False)


if __name__ == '__main__':
    
    app = QApplication(sys.argv)
    window = TicTacToe()
    window.show()
    sys.exit(app.exec())