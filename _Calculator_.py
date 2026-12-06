import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QGridLayout
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon

class basic_calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.showline = '0'
        self.first_number = 0
        self.second_number = 0
        self.operator = None
        self.history = ''
        self.is_result = False
        #window-management
        self.setWindowTitle('calculator')           
        self.resize(350, 250) #376, 318

        #layout
        self.grid_layout = QGridLayout()

        #history-line
        self.history_line = QLabel(f'{self.history}')
        self.history_line.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.grid_layout.addWidget(self.history_line, 0, 0, 1, 4)

        #show-line
        self.calc_line = QLabel(f'{self.showline}')
        self.calc_line.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.grid_layout.addWidget(self.calc_line, 1, 0, 1, 4)

        self.button_config = {
                    '+/-': (2, 0), 'C': (2, 1), '⌫': (2, 3),
            '7': (3, 0), '8': (3, 1), '9': (3, 2), '/': (3, 3), 
            '4': (4, 0), '5': (4, 1), '6': (4, 2), '*': (4, 3),
            '1': (5, 0), '2': (5, 1), '3': (5, 2), '-': (5, 3),
            '0': (6, 0), '=': (6, 1), '.': (6, 2), '+': (6, 3)      }

        for text, position in self.button_config.items():
            btn = QPushButton(text)

            #add-button
            if text == 'C' :
                self.grid_layout.addWidget(btn, position[0], position[1], 1, 2)
            elif text == '⌫':
                self.grid_layout.addWidget(btn, position[0], position[1], 1, 1)
            else:
                self.grid_layout.addWidget(btn, position[0], position[1])

            #signal-slot
            if text == 'C' :
                btn.clicked.connect(self.click_clear)
            elif text in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0'] :
                btn.clicked.connect(lambda checked, t = text: self.click_number(t))
            elif text in ['+', '-', '*', '/', '.'] :
                btn.clicked.connect(lambda checked, t = text: self.click_operator(t))
            elif text == '=' :
                btn.clicked.connect(self.click_equals)
            elif text == '⌫' :
                btn.clicked.connect(self.click_backspace)
            elif text == '+/-' :
                btn.clicked.connect(self.click_sign)

        #master-style
        master_style = """
            QWidget {
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            
            QLabel {
                background-color: #1a2635;
                color: #ffffff;
                padding-right: 10px;
                border: 1px solid #2c3e50;
                min-height: 45px;
                font-size: 20px;
                border-radius: 6px;
            }
            
            QPushButton {
                background-color: #2c3e50;
                color: #ffffff;
                font-size: 16px;
                font-weight: bold;
                border: none;
                border-radius: 6px;
                min-height: 45px;
            }

            QPushButton:hover {
                background-color: #34495e;
            }

            QPushButton:pressed {
                background-color: #1a252f;
            }
        """        
        
        self.setStyleSheet(master_style)
        self.setLayout(self.grid_layout)

    def click_sign(self):
        if self.showline == '0' or self.showline == '' :
            return
        
        self.showline = f'{self.format_number(float(self.showline)) * (-1)}'
        self.calc_line.setText(self.showline)

    def click_number(self, char):
        #this tells if the user is trying to input a 
        #new number over the previously obtained result by cicking =
        if self.is_result:
            self.showline = '0'
            self.is_result = False
            self.history_line.setText('')       

        if char != '0':
            if self.showline == '0' or self.showline == '':
                self.showline = f'{char}'
            else: 
                self.showline = f'{self.showline}{char}'
            self.calc_line.setText(self.showline)
        else:
            if self.showline == '0' or self.showline == '':             
                self.showline = '0'
            else:
                self.showline = f'{self.showline}0'
            self.calc_line.setText(self.showline)

    def click_operator(self, char):

        if self.is_result :
            if char == '.':    
                self.showline = '0'
                self.first_number = self.second_number = 0
                self.history_line.setText('')
            self.is_result = False

        if char == '.':                     
            if self.showline !='' and '.' not in self.showline :
                self.showline = f'{self.showline}.'
                self.calc_line.setText(self.showline)
            return
            
        #code attempt    
        if self.operator is not None and self.showline != '':
            self.second_number = float(self.showline)
            mid_result = 0
            
            if self.operator == '+': mid_result = self.first_number + self.second_number
            elif self.operator == '-': mid_result = self.first_number - self.second_number
            elif self.operator == '*': mid_result = self.first_number * self.second_number
            elif self.operator == '/':
                if self.second_number == 0:
                    self.calc_line.setText('ERROR: division by 0')
                    self.operator = None
                    self.showline = '0'
                    self.is_result = False
                    return
                else:
                    mid_result = self.first_number / self.second_number
            
            # The intermediate calculation result becomes the new baseline 'first_number'
            self.first_number = mid_result
            self.calc_line.setText(str(self.format_number(mid_result)))
        else:
            # Standard path: If no prior operator is pending, parse normally
            if self.showline != '':
                self.first_number = float(self.showline)

        # Apply the newly pressed operator and cycle the inputs
        self.operator = char
        self.history_line.setText(f'{self.format_number(self.first_number)} {char}')
        self.showline = ''

    def click_equals(self):
        if self.showline == '' or self.operator is None :
            return
        
        self.second_number = float(self.showline)
        result = 0

        if self.operator == '+':
            result = self.first_number + self.second_number
        elif self.operator == '-':
            result = self.first_number - self.second_number
        elif self.operator == '*':
            result = self.first_number * self.second_number
        elif self.operator == '/':
            if self.second_number == 0:
                self.calc_line.setText('ERROR: division by 0')
                self.operator = None
                self.showline = '0'
                self.is_result = False
                return
            else:    
                result = self.first_number / self.second_number

        self.show_history()
        
        self.showline = str(self.format_number(result))
        self.calc_line.setText(self.showline)
        self.operator = None
        self.is_result = True

    def format_number(self, val):
        if float(val).is_integer():
            return int(val)
        return val

    def show_history(self):
        fn = self.format_number(self.first_number)
        sn = self.format_number(self.second_number)
        self.history = f'{fn} {self.operator} {sn} ='
        self.history_line.setText(self.history)

    def click_clear(self):
        self.operator = None
        self.first_number, self.second_number = 0, 0
        self.showline = '0'
        self.history = ''
        self.history_line.setText(self.history)
        self.calc_line.setText(self.showline)
        self.is_result = False

    def click_backspace(self):
        if self.is_result:
            return

        if self.showline != '':
            self.showline = self.showline[0: -1]
            if self.showline == '':
                self.showline = '0'
        self.calc_line.setText(self.showline)



# ✨ NEW: Proper main block conditional guard wrapper layout
if __name__ == '__main__':
    
    app = QApplication(sys.argv)
    window = basic_calculator()
    window.show()
    sys.exit(app.exec())