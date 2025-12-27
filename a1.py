from tkinter import *
from PIL import Image, ImageTk

# creat  a window with a title bar and set its geometry as well
root = Tk()
root.title('image')
root.geometry('400x400')

# now use Image.open to opne and identity the given image file
 
upload = Image.open("img.jpg")




 #  convert this image to Tkinter  compatiable image 
image = ImageTk.PhotoImage(upload)


# addimage to Tkinter label 
label = Label(root, image=image, height=350, width=300)
label.place(x=50, y=0)
label2 = Label(root, text ="this is how u add image in Tkinter window ")
label2.place(x=40, y=360)

root.mainloop()