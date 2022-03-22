import cv2 
import os
from time import strftime
from tkinter import Canvas, Label, Tk
from PIL import Image, ImageTk
import random

from matplotlib.pyplot import fill

class pelotas():

    def __init__(self,x,y,r,canvas):
        

        self.__r__ = random.randint(10,50)
        self.__pos_x__ = random.randint(self.__r__,width)
        self.__pos_y__ = random.randint(self.__r__,height)
        self.__canvas__ = canvas

        x0 = self.__pos_x__- self.__r__
        x1 = self.__pos_x__+ self.__r__
        y0 = self.__pos_y__- self.__r__
        y1 = self.__pos_y__+ self.__r__

        self.__canv_Oval__ = canvas.create_oval(
            x0,
            y0,
            x1,
            y1,
            fill = "#" + hex(random.randint(10,16777215)).replace("0x","").zfill(6)
            )

        self.__vel_x__ = random.randint(5,10)
        self.__vel_y__ = random.randint(1,15)

    def get_oval (self):
        return(self.__canv_Oval__)

    def __jump__(self):

        if self.__pos_x__ <= 0:
            self.__vel_x__  = -self.__vel_x__
        elif self.__pos_x__ >= width:
            self.__vel_x__  = -self.__vel_x__

        if self.__pos_y__ <= 0:
            self.__vel_y__ = -self.__vel_y__
        elif self.__pos_y__ >= height:
            self.__vel_y__ = -self.__vel_y__

        self.__canvas__.move(self.__canv_Oval__,self.__vel_x__,self.__vel_y__)
        self.__pos_y__ += self.__vel_y__
        self.__pos_x__ += self.__vel_x__
        
        self.__canvas__.after(17, self.__jump__)



    

root = Tk()

root.configure(background='black')
width = root.winfo_screenwidth()
height = root.winfo_screenheight()

velx = 10
vely = 10



label =Canvas(root, width=width,height=height ,background = 'black' )
lbl = Label(root, font = ('arial', 72, 'bold'),
                background = '#ff0000',
                foreground = 'white') 
        
root.overrideredirect(1) #Remove border
label.pack(fill = "both", expand = 1)
list_pelotas = []

for i in range(50):

    list_pelotas.append( pelotas(100,100,50,label) )
    list_pelotas[i].__jump__()

lbl.pack()
lbl.place(x=0,y=(width-lbl.winfo_width())/2)

label.bind("<Key>",lambda e:root.destroy())
label.bind("<Button-1>",lambda e:root.destroy())


def Reloj():
    global velx
    global vely


    vel = 5
    string = strftime('%I:%M:%S %p')
    if lbl.winfo_rootx() <= 0:
        velx = 3*vel
    elif lbl.winfo_rootx() + lbl.winfo_width() >= width:
        velx = -.75*vel

    if lbl.winfo_rooty() <= 0:
        vely = vel
    elif lbl.winfo_rooty() + lbl.winfo_height() >= height:
        vely = -vel

    lbl.configure(text = string)
    lbl.place(
        y=(height - lbl.winfo_height())/2,
        x= lbl.winfo_rootx() + (velx)
        )
    lbl.after(16, Reloj)






if __name__ == "__main__" : 
     
    
    Reloj()
    root.mainloop()
        