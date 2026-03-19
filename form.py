from tkinter import*

win = Tk()
win.title("Форма реєстрації")
win.geometry("600x500")
win.configure(bg="#8FD18F")

#іконка
icon = PhotoImage(file="free-icon-online-9140838.png")
win.iconphoto(False, icon)

# заголовок
title = Label(win, text="Форма реєстрації", font=("Arial", 16), bg="#8FD18F")
title.pack(pady=10)

# картинка
img = PhotoImage(file="free-icon-registration-form-5569751.png")
image = Label(win, image=img)
image.pack(pady=10)

# Прізвище
label_lastname = Label(win, text="Прізвище:", bg="#8FD18F")
label_lastname.pack()
entry_lastname = Entry(win, width=30)
entry_lastname.pack(pady=5)

# Ім'я
label_name = Label(win, text="Ім'я:", bg="#8FD18F")
label_name.pack()
entry_name = Entry(win, width=30)
entry_name.pack(pady=5)

# Email
label_email = Label(win, text="Електронна пошта:", bg="#8FD18F")
label_email.pack()
entry_email = Entry(win, width=30)
entry_email.pack(pady=5)

# кнопка
def submit():
    print("Прізвище:", entry_lastname.get())
    print("Ім'я:", entry_name.get())
    print("Email:", entry_email.get())

btn = Button(win, text="Зареєструватися", command=submit)
btn.pack(pady=15)