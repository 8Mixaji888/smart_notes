#начни тут создавать приложение с умными заметками
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, 
                              QWidget, QLabel, 
                              QVBoxLayout, QHBoxLayout, 
                              QPushButton, QTextEdit, 
                              QListWidget, QLineEdit,
                              QInputDialog
)
import json

dict_notes = {
    'Добро пожаловать!': {
        'text': 'Это самое лучшее приложение для заметок в мире!',
        'tags': ['добро', "инструкция"]
    }
}

# with open('notes.json', 'w', encoding='utf-8') as json_file:
#     json.dump(dict_notes, json_file, ensure_ascii=False, sort_keys=True)

def show_result():
    name = l_list_notes.selectedItems()[0].text()
    text_area.setText(dict_notes[name]['text'])
    l_list_tags.clear()
    l_list_tags.addItems(dict_notes[name]['tags'])

app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Умные заметки')
main_win.resize(800,800)

# Ввод текста
text_area = QTextEdit()
text_enter_tag = QLineEdit()

# Надписи
lb_list_notes = QLabel('Список заметок')
lb_list_tags = QLabel('Список тегов')

# Список виджетов
l_list_notes = QListWidget()
l_list_tags = QListWidget()

# Кнопки
btn_create_note = QPushButton('Создать заметку') 
btn_delete_note = QPushButton('Удалить заметку')
btn_save_note = QPushButton('Сохранить заметку')
btn_create_tag = QPushButton('Добавить к заметке')
btn_delete_tag = QPushButton('Открепить от заметки')
btn_find_tag = QPushButton('Искать заметки по тегу')

# Настройка виджетов
text_enter_tag.setPlaceholderText('Введите тег')

# Расположение виджетов
main_layout = QHBoxLayout()

col1 = QVBoxLayout()
col2 = QVBoxLayout()

row_layout1 = QHBoxLayout()
row_layout2 = QHBoxLayout()
row_layout3 = QHBoxLayout()
row_layout4 = QHBoxLayout()

row_layout1.addWidget(lb_list_notes)
row_layout2.addWidget(btn_create_note)
row_layout2.addWidget(btn_delete_note)
row_layout3.addWidget(lb_list_tags)
row_layout4.addWidget(btn_create_tag)
row_layout4.addWidget(btn_delete_tag)

col1.addWidget(text_area)
col2.addLayout(row_layout1)
col2.addWidget(l_list_notes)
col2.addLayout(row_layout2)
col2.addWidget(btn_save_note)
col2.addLayout(row_layout3)
col2.addWidget(l_list_tags)
col2.addWidget(text_enter_tag)
col2.addLayout(row_layout4)
col2.addWidget(btn_find_tag)

main_layout.addLayout(col1)
main_layout.addLayout(col2)


main_win.setLayout(main_layout)
main_win.show()

def add_note():
    new_text, ok = QInputDialog.getText(main_win, 'Добавить заметку', 'Название заметки')
    if ok and new_text != '':
        dict_notes[new_text]={'text':'','tags':[]}
        l_list_notes.addItems([new_text])
        l_list_tags.addItems(dict_notes[new_text]['tags'])
        print(dict_notes)

def del_note():
    if l_list_notes.selectedItems():
        key = l_list_notes.selectedItems()[0].text()
        del dict_notes[key]
        text_area.clear()
        l_list_notes.clear()
        l_list_tags.clear()
        l_list_notes.addItems(dict_notes)
        with open('notes.json', 'w', encoding='utf-8') as json_file:
            json.dump(dict_notes, json_file, ensure_ascii=False, sort_keys=True)
        print(dict_notes)

def save_note():
    if l_list_notes.selectedItems():
        key = l_list_notes.selectedItems()[0].text()
        dict_notes[key]['text']=text_area.toPlainText()
        with open('notes.json', 'w', encoding='utf-8') as json_file:
            json.dump(dict_notes, json_file, ensure_ascii=False, sort_keys=True)

def add_tag():
    if l_list_notes.selectedItems():
        key = l_list_notes.selectedItems()[0].text()
        tag = text_enter_tag.text()
        if not tag in dict_notes[key]['tags']:
            dict_notes[key]['tags'].append(tag)
            l_list_tags.addItem(tag)
            text_enter_tag.clear()

def del_tag():
    if l_list_notes.selectedItems():
        key = l_list_notes.selectedItems()[0].text()
        tag = l_list_tags.selectedItems()[0].text()
        dict_notes[key]['tags'].remove(tag)
        l_list_tags.clear()
        l_list_tags.addItems(dict_notes[key]['tags'])
        with open('notes.json', 'w', encoding='utf-8') as json_file:
            json.dump(dict_notes, json_file, ensure_ascii=False, sort_keys=True)

def search_note():
    if btn_find_tag.text() == 'Искать заметки по тегу':
        tag = text_enter_tag.text()
        filtered_notes = {}
        if tag:
            for note in dict_notes:
                if tag in dict_notes[note]['tags']:
                    filtered_notes[note]=dict_notes[note]
            l_list_notes.clear()
            l_list_tags.clear()
            l_list_notes.addItems(filtered_notes)
            btn_find_tag.setText('Сбросить поиск')
    else:
        text_enter_tag.clear()
        l_list_notes.clear()
        l_list_tags.clear()
        l_list_notes.addItems(dict_notes)
        btn_find_tag.setText('Искать заметки по тегу')


with open('notes.json', 'r', encoding='utf-8') as json_file:
    dict_notes = json.load(json_file)

l_list_notes.addItems(dict_notes)

l_list_notes.itemClicked.connect(show_result)
btn_create_note.clicked.connect(add_note)
btn_delete_note.clicked.connect(del_note)
btn_save_note.clicked.connect(save_note)
btn_create_tag.clicked.connect(add_tag)
btn_delete_tag.clicked.connect(del_tag)
btn_find_tag.clicked.connect(search_note)

app.exec_()