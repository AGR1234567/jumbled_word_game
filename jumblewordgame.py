from tkinter import*
import random

window = Tk()
window.title('Jumbled Word Game')
window.geometry('500x500+500+150')
window.configure(background = 'black')

answers = ["apple", "mango", "banana", "achieve", "kolkata", "evening", "servant", "receiver",
    "london", "ferrari", "hollow", "horror", "master", "morning", "bottle", "pen", 
    "router", "copy", "narrow", "wide", "dive", "love", "block", "rights", "simple",
    "deaf", "single", "knight", "hope"]

words = [    "plpae", "gnoam", "annaba", "hvecaie", "kktlaoa", "gneinve", "esvrant", "rievecer",
    "londno", "rrraife", "wllhao", "ohrorr", "mtsaer", "mrnoing", "ltbtoe", "enp",
    "ruoter", "pcoy", "rronaw", "wdie", "eivd", "elvo", "klboc", "rgihts", "pmlise",
    "dfea", "glisne", "ghtnki", "opeh"]

num = random.randrange(0, len(words), 1)
correct = 0
ttl_attempts = 0
score = ''

def reset():
    global num
    num = random.randrange(0, len(words), 1)
    l2.config(text = words[num])
    entry.delete(0, ENT)

l1 = Label(window, text = 'Jumbled Word Game', fg = 'white', bg = 'black', font = ('Verdana', 28))
l1.pack(pady = 5)
l2 = Label(window, fg = 'white', bg = 'black', font = ('Verdana', 22))
l2.pack(ipady = 10, ipadx = 10, pady = 30)
ans = StringVar()
e1 = Entry(window, font = ('Verdana', 20), textvariable=ans)
e1.pack(ipady = 5, ipadx = 5)
b1 = Button(window, text = 'Check', font = ('Comic Sans MS', 20), width = 10, bg = 'blue', fg = 'orange', relief=GROOVE)
b1.pack(pady = 40)
b2 = Button(window, text = 'Reset', font = ('Comic Sans MS', 20), width = 10, bg = 'blue', fg = 'orange', relief=GROOVE)
b2.pack()
l3 = Label(text = '', font = ('Verdana', 20), bg = 'black', fg = 'red')
l3.pack(side = LEFT, padx = 10, pady = 10)

window.mainloop()