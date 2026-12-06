import sys
from PyQt6.QtGui import QMouseEvent
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QPushButton, QVBoxLayout, QLineEdit, QLabel, QListWidget
from PyQt6.QtWidgets import QGridLayout, QMessageBox, QListWidgetItem, QAbstractItemView, QHBoxLayout, QCheckBox, QScrollArea
from PyQt6.QtCore import Qt, QTimer         #from PyQt6.QtGui import QIcon 
from typing import cast, Optional           #from PyQt6.QtGui import QColor
from datetime import datetime, date

class store_tasks :
    def __init__(self, description : str) :
        self.description = description
        self.status = 'not done'
        self.completed_at = None 
    def toggle_status(self): 
        self.status = 'done' if self.status == 'not done' else 'not done'
        self.completed_at = datetime.now().strftime("%d-%m-%y\t%I:%M:%S %p") if self.status == 'done' else None

class ClickableLineEdit(QLineEdit) :
    def __init__ (self, click_callback = None, *args, **kwargs) :
        super().__init__(*args, **kwargs)
        self.click_callback = click_callback
    def mousePressEvent(self, event) -> None :
        super().mousePressEvent(event)
        if self.click_callback :
            self.click_callback()

#<mousePressEvent> is a low level operating system event method so we need to intercept it and give it extra functions to do
#<clicked> from btn.clicked is a signal, we can attach multiple function to same signal that is coming from one widget
#so we don't need to create a class to intercept the clicked signla coming from boxcheck to set its row as setCurrentRow

class TaskDetailWindow(QWidget) :
    def __init__ (self, task_data : store_tasks, task_index : int) :
        super().__init__()
        self.setWindowTitle('task details')
        self.setFixedSize(450, 222)


        layout = QGridLayout()

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)


        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)

        label_task = QLabel(f'<b>task</b> : {task_data.description}')
        label_task.setWordWrap(True)
        label_task.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)

        scroll_area.setWidget(label_task)



        label_status = QLabel(f'<b>status</b> : {task_data.status}')
        label_comp_at = QLabel(f'<b>completed at</b> : {task_data.completed_at or 'N/A'}')
    

        layout.addWidget(scroll_area, 0, 0)
        layout.addWidget(label_status, 1, 0)
        layout.addWidget(label_comp_at, 2, 0)

        master_style = """
        QWidget {
                background-color: #111924;  }
        QPushButton {
                background-color: #1a2635;
                color: #ffffff;
                border: 1px solid #2c3e50;
                border-radius: 6px;
                min-height: 24px            }

        QLabel {
                background-color: #1a2635;
                color: #ffffff;
                padding-right: 5px;
                border: 1px solid #2c3e50;
                border-radius: 2px;
                padding: 5px; 
                min-height: 24px;           }

        QPushButton:hover {
                background-color: #28394f;  }

        QPushButton:pressed {
                background-color: #111a24;  }
        """
        self.setStyleSheet(master_style)

        self.setLayout(layout)

class ToDo(QMainWindow) :
    def __init__(self) -> None:
        super().__init__()
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.setWindowTitle('ToDo')
        self.resize(600, 500)

        self.source_list : list[store_tasks] = []
        self.done_counter = 0
        self.focus_index : int = 0
        self.detail_window = None
        self.rows_moving : bool = False


        main_layout = QGridLayout(central_widget)

        #widgets and buttons
        self.clear_btn = QPushButton('Clear All')
        self.label_counter = QLabel(f'{self.done_counter} out of {len(self.source_list)} done')
        self.show_data_btn = QPushButton('Show All Data')
        self.list_widget = QListWidget()
        self.label_counter.setAlignment(Qt.AlignmentFlag.AlignCenter)


        self.list_widget.setDragEnabled(True)
        self.list_widget.setAcceptDrops(True)
        self.list_widget.showDropIndicator()
        self.list_widget.setDragDropMode(QAbstractItemView.DragDropMode.InternalMove)
        self.list_widget.setDefaultDropAction(Qt.DropAction.MoveAction)


        #signal slot
        self.clear_btn.clicked.connect(self.all_clear)
        self.show_data_btn.clicked.connect(self.show_full_task)
        a = self.list_widget.model()
        if a is not None : a.rowsMoved.connect(self.rows_moved)
        
        main_layout.addWidget(self.clear_btn, 0, 0, 1, 1)
        main_layout.addWidget(self.show_data_btn, 0, 1, 1, 1)
        main_layout.addWidget(self.label_counter, 0, 2, 1, 1)
        main_layout.addWidget(self.list_widget, 1, 0, 1, 3)



        master_style = """
        QWidget {
        }
        QPushButton {
                background-color: #1a2635;
                color: #ffffff;
                border: 1px solid #2c3e50;
                border-radius: 6px;
                min-height: 24px }

        QLabel {
                background-color: #1a2635;
                color: #ffffff;
                padding-right: 5px;
                border: 1px solid #2c3e50;
                border-radius: 2px; 
                min-height: 24px;}

        QPushButton:hover {
                background-color: #28394f;}

        QPushButton:pressed {
                background-color: #111a24;}

                
        QLineEdit {
                background-color: #2d3d52;
                color: #ffffff;
                padding-right: 5px;
                border: 1px none #2c3e50;
                border-radius: 6px;
                min-height: 24px;     }

        QLineEdit[currently="not done"] {
                background-color: #2d3d52;
                color: #ffffff;
                padding-right: 5px;
                border: 1px none #2c3e50;
                border-radius: 6px;
                min-height: 24px;    }

        QLineEdit[currently="done"] {
                color: #808080; 
                font-weight: none; 
                background-color: #1a2635;
                min-height: 24px;  }
        QLabel#drag_handle {
                padding: 0px; 
                font-weight: bold; 
                border-radius: 8px; 
                background-color: transparent; 
                border: 1px solid #2c3e50;   }

        """
        central_widget.setStyleSheet(master_style)

        self.screen_update()

#---------------------------------------

    def current_focus(self, index) :
        
        self.list_widget.setCurrentRow(index)

    def screen_update(self) :
        
        self.done_counter = sum(1 for task in self.source_list if task.status == 'done')
        self.label_counter.setText(f'{self.done_counter} out of {len(self.source_list)} done')

        self.rows_moving = True
        self.list_widget.blockSignals(True)
        self.list_widget.clear()

        for i, task in enumerate(self.source_list) :

            self.render_row(task, i)


            pass
                
        self.list_widget.blockSignals(False)
        
        new_line_edit = self.render_row()
        new_line_edit.setFocus()
        
        self.rows_moving = False

        self.list_widget.setCurrentRow(-1) #after empty row is inserted the current_focus is removed from the previosly active row

    def render_row (self, task : Optional[store_tasks] = None, index : Optional[int] = None) -> QLineEdit:
        item = QListWidgetItem()
        row_widget = QWidget()
        H_layout = QHBoxLayout(row_widget)
        H_layout.setContentsMargins(5, 2, 5, 2) # Tight padding inside the row

        #label
        drag_label = QLabel('⁝⁝')
        drag_label.setObjectName('drag_handle')
        drag_label.setFixedWidth(24)
        drag_label.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter)
        #drag_label.setCursor(Qt.CursorShape.OpenHandCursor)
        drag_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)



        #checkbox
        boxcheck = QCheckBox()
        boxcheck.setFixedWidth(25)

        #task input output
        if index is not None :
            line_edit = ClickableLineEdit(click_callback=lambda idx=index: self.current_focus(idx))
        else :
            line_edit = ClickableLineEdit(click_callback=lambda : self.current_focus(-1))
                                #passing -1 to setCurrentRow says to listwidget to clear any active selection
                                #also can give len(self.source_list) since length of source_list and number of rows inside list_wdiget
                                #is same so passing len(self.source_list) set the last input for new task row as selected
        
        
        #remove btn
        rem_btn = QPushButton('🗑️')
        rem_btn.setFixedWidth(25)

        H_layout.addWidget(drag_label)
        H_layout.addWidget(boxcheck)
        H_layout.addWidget(line_edit)
        H_layout.addWidget(rem_btn)

        row_widget.setLayout(H_layout)
        item.setSizeHint(row_widget.sizeHint())
        self.list_widget.addItem(item)
        self.list_widget.setItemWidget(item, row_widget)

        

        if task and index is not None :
                line_edit.setText(task.description)
                line_edit.setProperty('currently', task.status)

                if task.status == 'done' :
                    font = line_edit.font()
                    font.setStrikeOut(True)
                    line_edit.setFont(font)
                
                line_edit.style().unpolish(line_edit)       # type: ignore
                line_edit.style().polish(line_edit)         # type: ignore
                
                boxcheck.setChecked(task.status == 'done')
                line_edit.textChanged.connect(lambda text, idx = index : setattr(self.source_list[idx], 'description', text))
                boxcheck.clicked.connect(lambda checekd, row_index = index : self.toggle_checkbox_update(row_index))
                rem_btn.clicked.connect(lambda checked, row_index = index : self.task_remove(row_index))
                            #boxcheck.clicked.connect(lambda : self.current_focus(index)) see expla below ClickableLineEdit class def

        else :
            drag_label.setText('')
            item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsDragEnabled)
            
            line_edit.setPlaceholderText('input task and press enter to confirm')
            line_edit.returnPressed.connect(lambda : self.press_enter(line_edit))
            boxcheck.setEnabled(False)
            rem_btn.setDisabled(True)
        
        return line_edit

    def press_enter(self, line_edit) :
        text = line_edit.text().strip() # Correctly grabs what the user actually typed!
        
        if text: # Make sure they didn't just type empty spaces
            self.source_list.append(store_tasks(text))
            

            for index, task in enumerate(self.source_list) :
                print(f'{index} : {task.description} \t \t {task.status} \t \t {task.completed_at}')
            print ()

            self.screen_update()

    def toggle_checkbox_update(self, row_index) :
        if row_index < len(self.source_list) :
            self.source_list[row_index].toggle_status()     #firs change the internal values
            
            self.screen_update()                            #update entire screen to reflect boxcheck being chekced
            self.current_focus(row_index)       #then set focus to row so that sreen_update doesn't clear the setCurrentRow since
                                                #screen_update always clears the full screen
       
    def all_clear(self) :
        if self.source_list == [] :
            return

        reply = QMessageBox.question(self, 'Clear All',
                                     'Are you sure you want to remove all tasks',
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if reply == QMessageBox.StandardButton.Yes :
            self.source_list.clear()
            self.screen_update()

    def task_remove(self, row_index) :
        if self.source_list != [] and row_index < len(self.source_list) :

            print (f'this will remove index {row_index}')
            self.source_list.pop(row_index)
            self.screen_update()

    def show_full_task(self) :
        selected_item = self.list_widget.currentItem()
        if selected_item is  None:
            return
        item_index = self.list_widget.row(selected_item)
        if item_index < len(self.source_list) :
            print (f'show task for {item_index}')

            self.detail_window = TaskDetailWindow(self.source_list[item_index], item_index)
            self.detail_window.show()
        
    def rows_moved(self, parent, start, end, destination, row) :
        if self.rows_moving or start >= len(self.source_list):
            self.screen_update()
            return

        current_item = self.list_widget.item(start)
        if current_item is not None:
            
            if  row > len(self.source_list) :
                drop_row = len(self.source_list) - 1
            else :
                drop_row = row if row < start else row - 1

            source_item = self.source_list.pop(start)
            self.source_list.insert(drop_row, source_item)

            self.screen_update()



if __name__ == '__main__' :
    app = QApplication(sys.argv)
    window = ToDo()
    window.show()
    sys.exit(app.exec())


#line source_list : list[store_tasks] = []
#we do this to tell vscode that this var will be storing instance of this class only
#plus it allows for autocomplete since vscode will recognise we are trying to pull from a list of this class instnace