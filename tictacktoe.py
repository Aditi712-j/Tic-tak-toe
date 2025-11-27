from tkinter import *

Window=Tk()
Window.title("Tic Tac Toe Game")
Window.geometry("400x400")
buttons = []   
restart_btn = None 


frame1=Frame(Window)
frame1.pack()
titlelabel=Label(frame1,text="tic tac toe",font=("Arial",20),bg="Orange")
titlelabel.pack()
frame2=Frame(Window)
frame2.pack()

board={1:"",2:"",3:"",4:"",5:"",6:"",7:"",8:"",9:""}

def Restart():
    global turn, restart_btn
    turn = "x"

    for i in board:
        board[i] = ""

    for btn in buttons:
        btn["text"] = " "
    
    for widget in frame2.grid_slaves(row=3):
        widget.destroy() 

    if restart_btn is not None:
           restart_btn.pack_forget()
           restart_btn = None



def gameFinished():
    return checkForDraw() or checkwinner("x") or checkwinner("0")

def checkForDraw():
    for i in board.keys():
        if board[i]=="":
            return False
    return True   
    


def checkwinner(player):
    combos = [(1,2,3),(4,5,6),(7,8,9),(1,4,7),(2,5,8),(3,6,9),(1,5,9),(3,5,7)]
    for a,b,c in combos:
        if board[a] == board[b] == board[c] == player:
            return True
    return False
        
turn ="x"
def play(event):
    global turn
    button=event.widget

    buttontext=str(button)
    clicked=buttontext[-1]
    
    if clicked=="n":
        clicked=1
    else:
        clicked=int(clicked)

    print(clicked)


    if button["text"]!=" ":
        return
    if turn =="x":
        button["text"]="x"
        board[clicked]=turn
        if checkwinner(turn):
            WinLabel=Label(frame2,text=f"{turn} wins the game",font=10,bg="orange")
            WinLabel.grid(row=3,column=0,columnspan=3)
        turn="0"
    else:
        button["text"]="0"
        board[clicked]=turn
        if checkwinner(turn):
            WinLabel=Label(frame2,text=f"{turn} wins the game",font=10,bg="orange")
            WinLabel.grid(row=3,column=0,columnspan=3)
        turn="x"

    if checkForDraw():
        DrawLabel=Label(frame2,text="its a draw",font=10,bg="orange")
        DrawLabel.grid(row=3,column=0,columnspan=3)

    if gameFinished():
       global restart_btn
       if restart_btn is None:   # only create once
          restart_btn = Button(Window, text="Restart", font=20, bg="purple", command=Restart)
          restart_btn.pack()

    print(board)
    checkForDraw()



for row in range(3):
    for col in range(3):
        button = Button(frame2, text=" ", width=4, height=3,bg="yellow",font="30")
        button.grid(row=row, column=col)
        button.bind("<Button-1>",play)
        buttons.append(button)

Window.mainloop()