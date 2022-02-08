import cv2 
import os
from time import strftime
from tkinter import Label, Tk
from PIL import Image, ImageTk

root = Tk()
width = root.winfo_screenwidth()
height = root.winfo_screenheight()

direccion = os.path.dirname(os.path.abspath(__file__))
print(direccion)


label =Label(root ,background = 'black' )
lbl = Label(root, font = ('arial', 52, 'bold'),
                background = '#ff0000',
                foreground = 'white') 
        
root.overrideredirect(1) #Remove border
label.pack(fill = "both", expand = 1)
lbl.pack()
lbl.place(x=0,y=(width-lbl.winfo_width())/2)

root.bind("<Key>",lambda e:root.destroy())
try:
    cap = cv2.VideoCapture((direccion + "\\Navidad.avi")) 
except Exception as e:
    print(e)
    input()

   
def Video(): 
      
  
    ret, frame = cap.read() 
    if ret == True:

        b = cv2.resize(frame,(width,height),fx=0,fy=0, interpolation = cv2.INTER_CUBIC)
        
        cv2image= cv2.cvtColor(b,cv2.COLOR_BGR2RGB)
        img = Image.fromarray(cv2image)

        # Convert image to PhotoImage
        imgtk = ImageTk.PhotoImage(image = img)
        label.imgtk = imgtk
        label.configure(image=imgtk)
   
    else:

        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
   

    label.after(17, Video)

def Reloj():
    string = strftime('%I:%M:%S %p')
    lbl.configure(text = string)
    lbl.place(y=0,x=(width-lbl.winfo_width())/2)
    lbl.after(1000, Reloj)






if __name__ == "__main__" and (cap.isOpened() == True): 
     
    Video()
    Reloj()
    root.mainloop()
    cap.release()
        