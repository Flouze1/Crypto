"""
from tkinter import *
from tkinter import ttk
from tkinter import font
from tkinter.messagebox import showerror

#Кто хочет инжир из Лепе, пусть залезает на дерево.


root=Tk()

root.resizable(0,0)
root.iconbitmap(default='lock-padlock-symbol-for-protect_icon-icons.com_56926.ico')
root.geometry('700x300')


for c in range(2): root.columnconfigure(index=c, weight=1)
for r in range(3): root.rowconfigure(index=r, weight=1)


#Поле ввода сообщения, которое надо за/рас шифровать

font_text=font.Font(family='Arial',size=11)
font_title=font.Font(family='Arial',size=13)

en=Text(width=40,height=4,wrap='word',font=font_text)
en.grid(row=0,column=1, padx=5, pady=7,sticky=EW)


ys = ttk.Scrollbar(orient = "vertical", command = en.yview)
en["yscrollcommand"] = ys.set

lb_en=Label(text='Введите текст:',font=font_title)
lb_en.grid(row=0,column=1,padx=5,pady=5,sticky=N)

#Поле ввода открытого ключа
key_open=Entry(font=font_text)
key_open.insert(0,'')

lb_key_open=Label(text='Открытый ключ',font=font_title)


#Поле ввода закрытого ключа
key_close=Entry(font=font_text)
key_close.insert(0,'')

lb_key_close=Label(text='Закрытый ключ',font=font_title)

def encrypt(): #Функция для шифрования. В будущем надо будет реализовать чтобы шифровало выбранным методом
    open_text=en.get()
    alg=combobox.get()
    print(open)

    match(alg):
        case('Шифр АТБАШ'):
            fin['text']=Atbash_encode(open_text)
        case('Шифр Цезаря'):
            fin['text'] =Chezar_encode(open_text)
        case('Квадрат Полибия'):
            fin['text'] =Poliby_encode(open_text)
def decrypt():  #Функция для дешифрования. В будущем надо будет реализовать чтобы дешифровало выбранным методом

    close_text = en.get()
    alg = combobox.get()

    match (alg):
        case ('Шифр АТБАШ'):
            fin['text'] = Atbash_decode(close_text)
        case ('Шифр Цезаря'):
            fin['text'] = Chezar_decode(close_text)
        case ('Квадрат Полибия'):
            fin['text'] = Poliby_decode(close_text)


def Atbash_encode(input_text):

    replace_sim={ #Словарь замены спец символов
        ',':'зпт',
        '.':'тчк',
        'ё':'е',
        ' ':'прб'
    }

    close_text=''
    replace={} #словарь замен
    open_text=''

    for i in input_text: #Проводм замену спец симвлов
        if (i in replace_sim):i=replace_sim.get(i)
        open_text+=i.lower()

    # Функция заполнения словаря который содержит символы открытого текста и соответствующие им замены
    def create_replace(open_text,replace):
        for i in open_text:
            if (i not in replace): #Проверяем добавлена ли уже в словарь замен
                replace[i]=chr((1103-ord(i))+1072) #Добавляем в словарь замен

    create_replace(open_text,replace)

    for i in open_text:
        close_text+=replace[i]

    return (close_text)
def Chezar_encode(input_text):

    if key_open.get() == '':
        showerror('Ошибка','Нужно ввести ключ')
        return ''


    key = int(key_open.get())
    replace_sim = {  # Словарь замены спец символов
        ',': 'зпт',
        '.': 'тчк',
        'ё': 'е',
        ' ': 'прб'
    }

    close_text = ''
    replace = {}  # словарь замен
    open_text = ''

    for i in input_text:  # Проводм замену спец симвлов
        if (i in replace_sim): i = replace_sim.get(i)
        open_text += i.lower()

    # Функция заполнения словаря который содержит символы открытого текста и соответствующие им замены
    def create_replace(open_text, replace):
        for i in open_text:
            if (i not in replace):  # Проверяем добавлена ли уже в словарь замен
                replace[i] = chr((ord(i)-1071+key)%32+1071)  # Добавляем в словарь замен

    create_replace(open_text, replace)

    for i in open_text:
        close_text += replace[i]

    return (close_text)
def Poliby_encode(input_text):
    alpf={}

    replace_sim = {  # Словарь замены спец символов
        ',': 'зпт',
        '.': 'тчк',
        'ё': 'е',
        ' ': 'прб'
    }

    open_text = ''

    for i in input_text:  # Проводм замену спец симвлов
        if (i in replace_sim): i = replace_sim.get(i)
        open_text += i.lower()

    # Для получения столбца берем сиволы-1 (для получения следующих+6) по модулю 6 т.е. для 'a' = (1072-3)%6 =1 . Получили столбец
    #Но если выходит 0 то +6

    #Для строк просто берем диапазоном
    replace={}
    for i in open_text:
        if (i not in replace):
            if (ord(i) - 3) % 6 == 0:
                b = 6
            else:
                b = (ord(i) - 3) % 6
            a = 1
            s = 1072
            e = 1077
            while (True):

                if ord(i) not in range(s, e + 1):
                    s += 6
                    e += 6
                    a += 1
                else:
                    break
            sim = f'{a}{b}'
            replace[i] = sim

    close_text=''
    for i in open_text:
        close_text+=replace[i]

    return (close_text)

def Atbash_decode(close_text):
    reverse_text=''

    reverse={} #словарь обратных замен

    # Функция заполнения словаря который содержит символы шифртекста и соответствующие им символы открытого текста
    def reverse_replace(close_text,reverse):
        for i in close_text:
            if (i not in reverse): #Проверяем добавлена ли уже в словарь обратных замен
                reverse[i]=chr((1103-ord(i))+1072) #Добавляем в словарь обратных замен
    reverse_replace(close_text,reverse)

    for i in close_text:
        reverse_text+=reverse[i]

    reverse_replace_sim={
        'зпт':',',
        'тчк':'.',
        'прб':' '
    }

    final_reverse=''
    i=0
    while i<(len(reverse_text)):
        if (reverse_text[i:i+3] in reverse_replace_sim):
            a=reverse_replace_sim.get(reverse_text[i:i+3])
            final_reverse+=a
            i+=3
            continue
        final_reverse+=reverse_text[i]
        i+=1

    return(final_reverse)
def Chezar_decode(close_text):

    if key_open.get() == '':
        showerror('Ошибка', 'Нужно ввести ключ')
        return ''


    key = int(key_open.get())

    reverse_text=''

    reverse={} #словарь обратных замен

    # Функция заполнения словаря который содержит символы шифртекста и соответствующие им символы открытого текста
    def reverse_replace(close_text,reverse):
        for i in close_text:
            if (i not in reverse): #Проверяем добавлена ли уже в словарь обратных замен
                reverse[i]=chr((ord(i)-1071-key)%32+1071) #Добавляем в словарь обратных замен
    reverse_replace(close_text,reverse)

    for i in close_text:
        reverse_text+=reverse[i]

    reverse_replace_sim={
        'зпт':',',
        'тчк':'.',
        'прб':' '
    }

    final_reverse=''
    i=0
    while i<(len(reverse_text)):
        if (reverse_text[i:i+3] in reverse_replace_sim):
            a=reverse_replace_sim.get(reverse_text[i:i+3])
            final_reverse+=a
            i+=3
            continue
        final_reverse+=reverse_text[i]
        i+=1

    return(final_reverse)
def Poliby_decode(input_text):
    alpf={}

    replace_sim = {  # Словарь замены спец символов
        ',': 'зпт',
        '.': 'тчк',
        'ё': 'е',
        ' ': 'прб'
    }

    close_text = ''

    for i in input_text:  # Проводм замену спец симвлов
        if (i in replace_sim): i = replace_sim.get(i)
        close_text += i.lower()

    # Для получения столбца берем сиволы-1 (для получения следующих+6) по модулю 6 т.е. для 'a' = (1072-3)%6 =1 . Получили столбец
    #Но если выходит 0 то +6

    #Для строк просто берем диапазоном
    replace={}
    for i in range(1072,1103+1):
        if (i not in replace):
            if ((i) - 3) % 6 == 0:
                b = 6
            else:
                b = ((i) - 3) % 6
            a = 1
            s = 1072
            e = 1077
            while (True):

                if (i) not in range(s, e + 1):
                    s += 6
                    e += 6
                    a += 1
                else:
                    break
            sim = f'{a}{b}'
            replace[sim] = chr(i)

    reverse_text=''
    i=0
    while (i in range(len(close_text)-1)):
        reverse_text+=replace[close_text[i]+close_text[i+1]]
        i+=2

    return (reverse_text)


#Кнопка шифрования
btn_en=Button(text="encrypt",command=encrypt,font=font_text)
btn_en.grid(column=0,row=1, padx=5, pady=5)

#Кнопка расшифрования
btn_de=Button(text="decrypt",command=decrypt,font=font_text)
btn_de.grid(column=0,row=2, padx=5, pady=5)

#Здесь будет выводиться рещультат операций
fin=Label(font=font_text)
fin.grid(column=2,row=2, padx=5, pady=5,sticky=EW)

def toggle_key_field(event=None):
    alg = combobox.get()
    if alg == "Шифр Цезаря" or alg =="Шифр Белазо":
        lb_key_open.grid(column=1, row=1, padx=3, pady=5,sticky=NW)
        key_open.grid(column=1, row=1, padx=3, pady=5,sticky=W)
    else:
        key_open.grid_forget()
        lb_key_open.grid_forget()



#Выпадающий список
algorithm_title=Label(text='Выберите алгоритм',font=font_title)
algorithm_title.grid(column=0,row=0, padx=5, pady=20,sticky=N)

algorithm = ["Шифр АТБАШ", "Шифр Цезаря", "Квадрат Полибия", "Шифр Тритемия","Шифр Белазо"]
combobox = ttk.Combobox(values=algorithm,height=10,width=20,state="readonly",font=font_text)
combobox.grid(column=0, row=0, padx=5, pady=5)

combobox.bind('<<ComboboxSelected>>', toggle_key_field)


root.mainloop()"""

import customtkinter as ctk
from tkinter.messagebox import showerror

# Настройка внешнего вида
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("green")

root = ctk.CTk()
root.resizable(0, 0)
root.iconbitmap(default='lock-padlock-symbol-for-protect_icon-icons.com_56926.ico')
root.geometry('700x400')

# Настройка сетки
for c in range(2): root.columnconfigure(index=c, weight=1)
for r in range(2): root.rowconfigure(index=r, weight=1)

# Шрифты
font_text = ctk.CTkFont(family='Arial', size=14)
font_title = ctk.CTkFont(family='Arial', size=18, weight="bold")

# ============= ПОЛЕ ВВОДА ТЕКСТА =============
lb_en = ctk.CTkLabel(root, text='Введите текст:', font=font_title,width=40)
lb_en.grid(row=0, column=1, padx=5, pady=10, sticky="n")  # W -> "w"

en = ctk.CTkTextbox(root, width=350, height=100, font=font_text, wrap="word")
en.grid(row=0, column=1, padx=50, pady=5,sticky='sw')  # EW -> "ew"

# ============= ПОЛЯ ДЛЯ КЛЮЧЕЙ =============
key_open = ctk.CTkEntry(root, font=font_text, placeholder_text="Введите ключ")
key_open.insert(0, '')

lb_key_open = ctk.CTkLabel(root, text='Открытый ключ:', font=font_title)

key_close = ctk.CTkEntry(root, font=font_text, placeholder_text="Введите ключ")
key_close.insert(0, '')

lb_key_close = ctk.CTkLabel(root, text='Закрытый ключ:', font=font_title)


# ============= ФУНКЦИИ ШИФРОВАНИЯ =============
def encrypt():
    open_text = en.get("0.0", "end-1c")
    alg = combobox.get()

    match alg:
        case 'Шифр АТБАШ':
            fin.configure(text=Atbash_encode(open_text))
        case 'Шифр Цезаря':
            fin.configure(text=Chezar_encode(open_text))
        case 'Квадрат Полибия':
            fin.configure(text=Poliby_encode(open_text))
        case 'Шифр Белазо':
            fin.configure(text=Belazo_encode(open_text))
        case 'Шифр Тритемия':
            fin.configure(text=Tritemy_encode(open_text))
def decrypt():
    close_text = en.get("0.0", "end-1c")
    alg = combobox.get()

    match alg:
        case 'Шифр АТБАШ':
            fin.configure(text=Atbash_decode(close_text))
        case 'Шифр Цезаря':
            fin.configure(text=Chezar_decode(close_text))
        case 'Квадрат Полибия':
            fin.configure(text=Poliby_decode(close_text))
        case 'Шифр Белазо':
            fin.configure(text=Belazo_decode(close_text))
        case 'Шифр Тритемия':
            fin.configure(text=Tritemy_decode(close_text))

def Atbash_encode(input_text):

    replace_sim={ #Словарь замены спец символов
        ',':'зпт',
        '.':'тчк',
        'ё':'е',
        ' ':'прб'
    }

    close_text=''
    replace={} #словарь замен
    open_text=''

    for i in input_text: #Проводм замену спец симвлов
        if (i in replace_sim):i=replace_sim.get(i)
        open_text+=i.lower()

    # Функция заполнения словаря который содержит символы открытого текста и соответствующие им замены
    def create_replace(open_text,replace):
        for i in open_text:
            if (i not in replace): #Проверяем добавлена ли уже в словарь замен
                replace[i]=chr((1103-ord(i))+1072) #Добавляем в словарь замен

    create_replace(open_text,replace)

    for i in open_text:
        close_text+=replace[i]

    return (close_text)
def Chezar_encode(input_text):

    if key_open.get() == '':
        showerror('Ошибка','Нужно ввести ключ')
        return ''


    key = int(key_open.get())
    replace_sim = {  # Словарь замены спец символов
        ',': 'зпт',
        '.': 'тчк',
        'ё': 'е',
        ' ': 'прб'
    }

    close_text = ''
    replace = {}  # словарь замен
    open_text = ''

    for i in input_text:  # Проводм замену спец симвлов
        if (i in replace_sim): i = replace_sim.get(i)
        open_text += i.lower()

    # Функция заполнения словаря который содержит символы открытого текста и соответствующие им замены
    def create_replace(open_text, replace):
        for i in open_text:
            if (i not in replace):  # Проверяем добавлена ли уже в словарь замен
                replace[i] = chr((ord(i)-1071+key)%32+1071)  # Добавляем в словарь замен

    create_replace(open_text, replace)

    for i in open_text:
        close_text += replace[i]

    return (close_text)
def Poliby_encode(input_text):
    alpf={}

    replace_sim = {  # Словарь замены спец символов
        ',': 'зпт',
        '.': 'тчк',
        'ё': 'е',
        ' ': 'прб'
    }

    open_text = ''

    for i in input_text:  # Проводм замену спец симвлов
        if (i in replace_sim): i = replace_sim.get(i)
        open_text += i.lower()

    # Для получения столбца берем сиволы-1 (для получения следующих+6) по модулю 6 т.е. для 'a' = (1072-3)%6 =1 . Получили столбец
    #Но если выходит 0 то +6

    #Для строк просто берем диапазоном
    replace={}
    for i in open_text:
        if (i not in replace):
            if (ord(i) - 3) % 6 == 0:
                b = 6
            else:
                b = (ord(i) - 3) % 6
            a = 1
            s = 1072
            e = 1077
            while (True):

                if ord(i) not in range(s, e + 1):
                    s += 6
                    e += 6
                    a += 1
                else:
                    break
            sim = f'{a}{b}'
            replace[i] = sim

    close_text=''
    for i in open_text:
        close_text+=replace[i]

    return (close_text)
def Tritemy_encode(input_text):
    #Кто хочет инжир из Лепе, пусть залезает на дерево.

    replace_sim={ #Словарь замены спец символов
        ',':'зпт',
        '.':'тчк',
        'ё':'е',
        ' ':'прб'
    }

    close_text=''
    open_text=''

    for i in input_text: #Проводм замену спец симвлов
        if (i in replace_sim):
            i=replace_sim.get(i)
        open_text+=i.lower()

    for i in range(len(open_text)):
        close_text+=chr(((ord(open_text[i])-1071+i+1)%32)+1071)

    return close_text
def Belazo_encode(input_text):

    if key_open.get() == '':
        showerror('Ошибка', 'Нужно ввести ключ')
        return ''

    key=key_open.get()

    replace_sim={ #Словарь замены спец символов
        ',':'зпт',
        '.':'тчк',
        'ё':'е',
        ' ':'прб'
    }

    close_text=''
    open_text=''

    for i in input_text: #Проводм замену спец симвлов
        if (i in replace_sim):i=replace_sim.get(i)
        open_text+=i.lower()

    k=0

    for i in range(len(open_text)):
        close_text+=chr(((ord(open_text[i]) - 1071 + ord(key[k]) - 1071) % 32) + 1070).lower()

        k+=1
        k%=len(key)

    return close_text

def Atbash_decode(close_text):
    reverse_text=''

    reverse={} #словарь обратных замен

    # Функция заполнения словаря который содержит символы шифртекста и соответствующие им символы открытого текста
    def reverse_replace(close_text,reverse):
        for i in close_text:
            if (i not in reverse): #Проверяем добавлена ли уже в словарь обратных замен
                reverse[i]=chr((1103-ord(i))+1072) #Добавляем в словарь обратных замен
    reverse_replace(close_text,reverse)

    for i in close_text:
        reverse_text+=reverse[i]

    reverse_replace_sim={
        'зпт':',',
        'тчк':'.',
        'прб':' '
    }

    final_reverse=''
    i=0
    while i<(len(reverse_text)):
        if (reverse_text[i:i+3] in reverse_replace_sim):
            a=reverse_replace_sim.get(reverse_text[i:i+3])
            final_reverse+=a
            i+=3
            continue
        final_reverse+=reverse_text[i]
        i+=1

    return(final_reverse)
def Chezar_decode(close_text):

    if key_open.get() == '':
        showerror('Ошибка', 'Нужно ввести ключ')
        return ''


    key = int(key_open.get())

    reverse_text=''

    reverse={} #словарь обратных замен

    # Функция заполнения словаря который содержит символы шифртекста и соответствующие им символы открытого текста
    def reverse_replace(close_text,reverse):
        for i in close_text:
            if (i not in reverse): #Проверяем добавлена ли уже в словарь обратных замен
                reverse[i]=chr((ord(i)-1071-key)%32+1071) #Добавляем в словарь обратных замен
    reverse_replace(close_text,reverse)

    for i in close_text:
        reverse_text+=reverse[i]

    reverse_replace_sim={
        'зпт':',',
        'тчк':'.',
        'прб':' '
    }

    final_reverse=''
    i=0
    while i<(len(reverse_text)):
        if (reverse_text[i:i+3] in reverse_replace_sim):
            a=reverse_replace_sim.get(reverse_text[i:i+3])
            final_reverse+=a
            i+=3
            continue
        final_reverse+=reverse_text[i]
        i+=1

    return(final_reverse)
def Poliby_decode(input_text):
    alpf={}

    replace_sim = {  # Словарь замены спец символов
        ',': 'зпт',
        '.': 'тчк',
        'ё': 'е',
        ' ': 'прб'
    }

    close_text = ''

    for i in input_text:  # Проводм замену спец симвлов
        if (i in replace_sim): i = replace_sim.get(i)
        close_text += i.lower()

    # Для получения столбца берем сиволы-1 (для получения следующих+6) по модулю 6 т.е. для 'a' = (1072-3)%6 =1 . Получили столбец
    #Но если выходит 0 то +6

    #Для строк просто берем диапазоном
    replace={}
    for i in range(1072,1103+1):
        if (i not in replace):
            if ((i) - 3) % 6 == 0:
                b = 6
            else:
                b = ((i) - 3) % 6
            a = 1
            s = 1072
            e = 1077
            while (True):

                if (i) not in range(s, e + 1):
                    s += 6
                    e += 6
                    a += 1
                else:
                    break
            sim = f'{a}{b}'
            replace[sim] = chr(i)

    reverse_text=''
    i=0
    while (i in range(len(close_text)-1)):
        reverse_text+=replace[close_text[i]+close_text[i+1]]
        i+=2

    return (reverse_text)
def Tritemy_decode(close_text):
    reverse_text=''

    for i in range(len(close_text)):
        reverse_text+=chr(((ord(close_text[i])-1071-i-1)%32)+1071)
        #print(close_text[i],chr(((ord(close_text[i])-1071-i-1)%32)+1071),ord(close_text[i]),ord(chr(((ord(close_text[i])-1071-i-1)%32)+1071)))

    reverse_replace_sim={
        'зпт':',',
        'тчк':'.',
        'прб':' '
    }

    final_reverse=''
    i=0
    while i<(len(reverse_text)):
        if (reverse_text[i:i+3] in reverse_replace_sim):
            a=reverse_replace_sim.get(reverse_text[i:i+3])
            final_reverse+=a
            i+=3
            continue
        final_reverse+=reverse_text[i]
        i+=1

    return (final_reverse)
def Belazo_decode(close_text):
    reverse_text = ''

    if key_open.get() == '':
        showerror('Ошибка', 'Нужно ввести ключ')
        return ''

    key=key_open.get()

    k=0

    for i in range(len(close_text)):
        # Расшифровка: C - K mod 32
        reverse_text += chr((ord(close_text[i]) - ord(key[k])) % 32 + 1072)  # 1072 = 'а'

        k += 1
        k %= len(key)

    reverse_replace_sim={
        'зпт':',',
        'тчк':'.',
        'прб':' '
    }

    final_reverse=''
    i=0
    while i<(len(reverse_text)):
        if (reverse_text[i:i+3] in reverse_replace_sim):
            a=reverse_replace_sim.get(reverse_text[i:i+3])
            final_reverse+=a
            i+=3
            continue
        final_reverse+=reverse_text[i]
        i+=1

    return (final_reverse)

# ============= КНОПКИ ШИФРОВАНИЯ/ РАСШИФРОВАНИЯ =============
btn_en = ctk.CTkButton(root, text="Зашифровать", command=encrypt,
                       font=font_text, width=120, height=35,
                       corner_radius=10)
btn_en.grid(column=0, row=1, pady=5, sticky="n")  # W -> "w"

btn_de = ctk.CTkButton(root, text="Расшифровать", command=decrypt,
                       font=font_text, width=120, height=35,
                       corner_radius=10)
btn_de.grid(column=0, row=1,  pady=50, sticky="n")  # W -> "w"
#padx=75,
# ============= РЕЗУЛЬТАТ =============
lb_result = ctk.CTkLabel(root, text="Результат:", font=font_title)
lb_result.grid(column=1, row=1, padx=5, pady=100,sticky='s')  # W -> "w"

fin = ctk.CTkLabel(root, text="", font=font_text, wraplength=400,
                   justify="left", anchor="w")
fin.grid(column=1, row=1, padx=5, pady=70, sticky="s")  # EW -> "ew"


# ============= ФУНКЦИЯ ОПРЕДЕЛЯЮЩАЯКОГДА ПОКАЗЫВАТЬ ПОЛЯ ДЛЯ КЛЮЧЕЙ =============
def toggle_key_field(event=None):
    alg = combobox.get()
    if alg == "Шифр Цезаря" or alg == "Шифр Белазо":
        lb_key_open.grid(column=1, row=1, padx=5, pady=5, sticky="nw")  # E -> "e"
        key_open.grid(column=1, row=1, padx=5, pady=35, sticky="nw")  # W -> "w"
    else:
        key_open.grid_forget()
        lb_key_open.grid_forget()


# ============= СПИСОК АЛГОРИТМОВ =============
algorithm_title = ctk.CTkLabel(root, text='Выберите алгоритм:', font=font_title)
algorithm_title.grid(column=0, row=0, padx=50, pady=10, sticky="n")  # NW -> "nw"

algorithm = ["Шифр АТБАШ", "Шифр Цезаря", "Квадрат Полибия",
             "Шифр Тритемия", "Шифр Белазо"]

combobox = ctk.CTkComboBox(root, values=algorithm,
                           font=font_text,
                           dropdown_font=font_text,
                           width=200,
                           state="readonly",
                           command=toggle_key_field)
combobox.grid(column=0, row=0, padx=50, pady=5)  # NW -> "nw"
combobox.set("Выберите шифр")

# Инициализация: скрываем поле ключа
key_open.grid_forget()
lb_key_open.grid_forget()

root.mainloop()
