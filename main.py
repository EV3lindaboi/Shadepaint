import tkinter as tk
from tkinter import *
from tkinter import filedialog,messagebox,ttk
import PIL.ImageGrab as ImageGrab
import PIL.ImageDraw as ImageDraw
import PIL.ImageTk as ImageTk
#Color shades,courtesy of Wikipedia
shadesred=["#FF0000","#ED1B24","#DB5A6B","#ED0A3F","#F2003C","#C40234","#ED2839","#A50021","#FB607F","#DC143C","#FFC0CB","#FF91A4","#C51E3A","#DC343B","#960018","#E60026","#DA2C43","#58111A","#65000B","#ED2939","#893F45","#CE2029","#AB4E52","#C08081","#BF4F51","#FF7F7F","#F08080","#733635","#674846","#E03C31","#E34234","#FFE4E1","#A91101","#FA8072","#F88379","#FDBCB4","#7C0902","#660000","#F4C2C2","#E44D2E","#8B0000","#B22222","#CD5C5C","#E62020","#800000","#A45953","#FF2400","#FF6347","#FE6F5E","#D05340","#BC8F8F","#905D5D","#FF2226"]
shadesyellow=["#FFFF00","#FFEF00","#FFFF99","#FFD300","#EFCC00","#FEDF00","#FCE883","#FFFFE0","#FFFFCC","#FFFACD","#EEED09","#FFFF66","#FDFF00","#FAFA37","#F8DE7E","#FADA5E","#FFD700","#FFE314","#FFD300","#EED202","#FFAA1D","#EEEA62","#DFFF00","#E3F988","#D1E231","#808000","#4B5320","#DADD98","#5D5D3D"]
shadesgreen=["#00FF00","#008000","#006400","#90EE90","#32CD32","#66FF00","#98FB98","#00FF40","#3FFF00","#39FF14","#00A550","#009F6B","#00A877","#00AD83","#01A368","#4B6F44","#05472A","#4F7942","#63B76C","#228B22","#F0FFF0","#29AB87","#4CBB17","#74C365","#98FB98","#21421E","#507D2A","#D0F0C0","#50C878","#DADD98","#49796B","#00A86B","#0BDA51","#2E8B57","#ACE1AF","#355E3B","#138808","#009000","#18453B","#0D5C33","#01411C","#00A693","#679267","#55DD33"]
shadescyan=["#00B7EB","#00FFFF","#F0FFFF","#B9F2FF","#0D98BA","#006D6F","#B2FFFF","#232B2B","#008B8B","#7DF9FF","#3AB09E","#E0FFFF","#20B2AA","#004953","#3AA8C1","#317873","#004958","#01796F","#00CCCC","#007474","#80DAEB","#008080","#81D8D0","#40E0D0","#43B3AE","#39A78D"]
shadesblue=["#0000FF","#333399","#0018A8","#0087BD","#0093AF","#1F75FE","#CCCCFF","#4000FF","#0000CD","#4B61D1","#545AA7","#1034A6","#4D4DFF","#00008B","#2E2787","#000080","#191970","#4C516D","#1E2952","#120A8F","#7289DA","#5865F2","#002E63","#89CFF0","#ADD8E6","#B0E0E6","#AFDBF5","#6CB4EE","#76ABDF","#246BCE","#0070BB","#318CE7","#1F305E","#007791","#002387","#224C98","#468FEA","#082567","#15F4EE","#367588"]
shadesmagenta=["#CA1F7B","#FF0090","#FF00FF","#D0417E","#F653A6","#8B008B","#FF1DCE","#9F4576","#9A114F","#CF71AF","#CF3476","#FF77FF","#AB274F","#DA70D6","#FAE6FA","#843179","#FE4EDA","#FF33CC","#AA98A9","#FC0FC0","#FF6FFF","#CC33CC","#EE82EE","#B284BE","#563C5C","#856088","#5B3256","#683068"]
shadesorange=["#FF8000","#FFA500","#FF8C00","#FF7900","#FF4F00","#F04A00","#FF5800","#FF7538","#CC6600","#FFEFD5","#FFE5B4","#FED8B1","#FBCEB1","#FDBCB4","#FF9966","#F1B42F","#ED9121","#FF9F00","#EE7F2D","#FF8200","#E86100","#F28500","#FF7F50","#FF7518","#F94D00","#F4C430","#DAA520","#E8AC41","#FE5A1D","#EC5800","#E09540","#D99058","#C46210","#BF5700","#B56917","#964B00","#F8C8B0"]
shadeschartreuse=["#80FF00","#7FFF00","#DFFF00","#66FF00","#9ACD32","#ADFF2F","#BFFF00","#444C38","#A7FC00","#7CFC00","#8AB800","#4CBB17"]
shadesspringgreen=["#00FF80","#00FF7F","#00FA9A","#177245","#F5FFFA","#2E8B57","#3CB371","#7FFFD4","#A7FC00","#50C878","#40826D","#00A550","#009F6B","#00A877","#00AD83","#1CAC78","#00FF40","#4FFFB0","#013220","#03C03C","#76FF7A","#A3C1AD","#00CC99","#AAF0D1","#3EB489","#30BA8F","#00A693","#9FE2BF","#009E60","#123524","#00A86B","#0BDA51","#A8C3BC","#1B4D3E","#00563B","#006A4E","#00693E","#00AB66","#00573F","#01411C","#043927","#50C878","#009150","#00853E","#014421","#49796B","#C0E8D5","#8DA399","#4D5D53"]
shadesazure=["#0080FF","#F0FFFF","#F0F8FF","#87CEFA","#89CFF0","#87CEEB","#00BFFF","#007BA7","#87D3F8","#1164B4","#73C2FB","#8AB9F1","#B9D9EB","#45B1E8","#4B92DB","#6495ED","#318CE7","#1E90FF","#0070FF","#2D68C4","#0059CF","#4169E1","#4997D0","#7C9ED9","#5D89BA","#3E8EDE","#0076B6","#5D8AA8","#4682B4","#0072BB","#26619C","#002366","#ADD8E6","#89CFF0","#0087BD","#0093AF","#AFDBF5","#0070BB","#6CB4EE","#003262","#1F75FE","#76ABDF","#246BCE","#224C98","#468FEA","#00356B","#011F5B","#082567","#1F305E","#002387"]
shadesviolet=["#7F00FF","#8F00FF","#9F00FF","#EE82EE","#9400D3","#645394","#B284BE","#856088","#563C5C","#8806CE","#5B3256","#4C2882","#32174D","#6F2DA8","#B57EDC","#E0B0FF","#C9A0DC","#501098"]
shadesrose=["#FF0080","#FFF0F5","#FFE4E1","#FC89AC","#F77FBE","#FF66CC","#F9429E","#F653A6","#DE6FA1","#F64A8A","#E3256B","#FF33CC","#FE28A2","#C74375","#C21E56","#CF3476","#D71868","#B3446C","#A8516E","#FF004F","#E0115F","#DE6FA1","#B768A2","#C54B8C","#ED438D"]
shadesbrown=["#964B00","#A52A2A","#964C1D","#BC8F8F","#8A3324","#645452","#954535","#800000","#832A0D","#EDC9AF","#5C4033","#9F8170","#D2691E","#80461B","#DAA06D","#6B4423","#F4A460","#CD853F","#483C32","#5C5248","#7B3F00","#826644","#C19A6B","#D2B48C","#C3B091","#F5F5DC","#F8C898"]
shadespurple=["#800080","#66023C","#7851A9","#C71585","#BF00FF","#A020F0","#9370DB","#663399","#9F00C5","#FAE6FA","#E0B0FF","#D8BFD8","#DA70D6","#DF73FF","#DF00FF","#FE4EDA","#DE6FA1","#C54B8C","#B768A2","#9A4EAE","#4E2A84","#512888","#86608E","#880085","#6C3082","#702963","#78184A","#72246C","#301934"]
shadespink=["#FFC0CB","#FFB6C1","#FF69B4","#FF1493","#F1DDCF","#FFDDF4","#FDDDE6","#F9CCCA","#F4C2C2","#F7BFBE","#EFBBCC","#F2BDCD","#F2C1D1","#FFB7C5","#FFB3DE","#FBAED2","#FFBCD9","#FFA6C9","#FF91AF","#FC89AC","#F19CBB","#FF9899","#E68FAC","#DE6FA1","#FFDAE9","#FFE4E1","#E4717A","#F88379","#F88379","#DEA5A4","#D7837F","#893843","#C78B95","#C4AEAD","#E8CCD7","#DBB2D1","#997A8D","#E8C3BA","#EDCDC2","#D74894","#E4007C","#DA1884","#DE5285","#E63E62","#FB607F","#FD6C9E","#FF007F","#F77FBE","#FF66CC","#FF5CCD","#FF6FFF","#FC0FC0","#CF6BA9","#ED7A9B","#CC33CC","#F58092"]
shadeswhite=["#FFFFFF","#F5F5F5","#FFFAFA","#F0FFF0","#F5FFFA","#F0FFFF","#F0F8FF","#F8F8FF","#FFF5EE","#F5F5DC","#FDF5E6","#FFFAF0","#FFFFF0","#FAF0E6","#FFF0F5","#F4F5FA","#FEFEFA","#FFFAFA","#FFF8DC","#FFFDD0","#F1E9D2","#FAEBD7","#F7E7CE","#F0EAD6","#EFDFBB","#E3DAC9","#F3E5AB","#EEDC82","#FFDEAD","#EDEAE0"]
shadesgray=["#BEBEBE","#DCDCDC","#D3D3D3","#C0C0C0","#A9A9A9","#808080","#696969","#778899","#708090","#2F4F4F","#FFFFFF","#000000","#989898","#555555","#343434","#738678","#E5E4E2","#B2BEB5","#848482","#2A3439","#727472","#36454F","#928E85","#9090C0","#91A3B0","#6699CC","#6082B6","#5E716A","#4C5866","#CC8899","#AA98A9","#98817B","#8A7F8D","#483C32"]
shadesblack=["#000000","#696969","#002E63","#555D50","#555555","#36454F","#414A4C","#483C32","#3D0C02","#3C3731","#3B3C36","#353839","#343434","#0E0E10","#242124","#232B2B","#1B1B1B","#1A1110"]
allcolors = [shadesred,shadesyellow,shadesgreen,shadescyan,shadesblue,shadesmagenta,shadesorange,shadeschartreuse,shadesspringgreen,shadesazure,shadesviolet,shadesrose,shadesbrown,shadespurple,shadespink,shadeswhite,shadesgray,shadesblack]
chosenshade=shadesred
window=Tk()
window.title("Shadepaint")
window.geometry("950x600")
window.iconbitmap("resources/paint.ico")
window.resizable(False, False)
window.configure(bg="#ECE9D6")
redbar = PhotoImage(file='resources/title/red.png')
yellowbar = PhotoImage(file='resources/title/yellow.png')
greenbar = PhotoImage(file='resources/title/green.png')
cyanbar = PhotoImage(file='resources/title/cyan.png')
bluebar = PhotoImage(file='resources/title/blue.png')
magentabar = PhotoImage(file='resources/title/magenta.png')
orangebar = PhotoImage(file='resources/title/orange.png')
chartreusebar = PhotoImage(file='resources/title/chartreuse.png')
springgreenbar = PhotoImage(file='resources/title/springgreen.png')
azurebar = PhotoImage(file='resources/title/azure.png')
violetbar = PhotoImage(file='resources/title/violet.png')
rosebar = PhotoImage(file='resources/title/rose.png')
brownbar = PhotoImage(file='resources/title/brown.png')
purplebar = PhotoImage(file='resources/title/purple.png')
pinkbar = PhotoImage(file='resources/title/pink.png')
whitebar = PhotoImage(file='resources/title/white.png')
graybar = PhotoImage(file='resources/title/gray.png')
blackbar = PhotoImage(file='resources/title/black.png')
allbars = [redbar,yellowbar,greenbar,cyanbar,bluebar,magentabar,orangebar,chartreusebar,springgreenbar,azurebar,violetbar,rosebar,brownbar,purplebar,pinkbar,whitebar,graybar,blackbar]
current_x,current_y=0,0
pen_color = chosenshade[1]
eraser = "white"
if chosenshade ==shadeswhite:
    eraser="black"
#canvas
canvaw=512;canvah=512
canvas = Canvas(window,bd=0,relief=RIDGE,height=512,width=512)
canvas.place(x=62,y=0)
#Functions
def canvas_clear():
    canvas.delete("all")
def erasing():
    global pen_color
    pen_color = eraser
def save():
    file_name=filedialog.asksaveasfilename(defaultextension=".png",filetypes=[("PNG",".png"),("JPEG",".jpg"),("BMP",".bmp"),("TIFF",".tiff"),("TGA",".tga"),("DDS",".dds"),("WebP",".webp")])
    x=window.winfo_rootx() + canvas.winfo_x()
    y=window.winfo_rooty() + canvas.winfo_x()
    x1=x+canvas.winfo_width()
    y1=y+canvas.winfo_height()
    ImageGrab.grab().crop((x+2,y-60,x1-3,y1-65)).save(file_name)
    messagebox.showinfo("Shadepaint","Image is saved as "+ str(file_name))
def paint(event):
    canvas.create_oval(event.x,event.y,event.x,event.y,fill=pen_color,outline = pen_color,width=pen_size.get())
''' paintbucket script, not working properly
def fill(event):
    x=window.winfo_rootx() + canvas.winfo_x()
    y=window.winfo_rooty() + canvas.winfo_x()
    x1=x+canvas.winfo_width()
    y1=y+canvas.winfo_height()
    imageforfill = ImageGrab.grab().crop((x+2,y-60,x1-3,y1-65))
    ImageDraw.floodfill(imageforfill, (event.x,event.y), (0,0,255), border=None, thresh=0)
    im= ImageTk.PhotoImage(imageforfill)
    labely = Label(image=im) 
    labely.image = im
    canvas.create_image(512,512,anchor=SE,image=im)
#canvas.bind("<Button-1>",fill)
'''
canvas.bind("<B1-Motion>",paint)

def select_color(col):
    global pen_color
    pen_color = col
#Frame
toolbar = LabelFrame(window,relief=GROOVE ,bg="#ECE9D6",width=600)
toolbar.place(x=0,y=0,width=61,height=514)

color_frame = LabelFrame(window,relief=GROOVE ,bg="#ECE9D6",width=600)
color_frame.place(x=0,y=513,width=952,height=245)
#Tools
imagecanv=PhotoImage(file='resources/paint/clearcanvas.png')
canvas_clear_b1=Button(toolbar,bg="#ECE9D6",image=imagecanv,command=canvas_clear)
canvas_clear_b1.grid(row=0,column=0)

imageeraser=PhotoImage(file='resources/paint/eraser.png')
eraser_b2=Button(toolbar,bg="#ECE9D6",image=imageeraser,command=erasing)
eraser_b2.grid(row=1,column=0)

imagesave=PhotoImage(file='resources/paint/save.png')
save_b3=Button(toolbar,bg="#ECE9D6",image=imagesave,command=save)
save_b3.grid(row=2,column=0)


brusboxtext = Label(window,anchor=W,bg="#ECE9D6",width=13,text="Brush and\neraser size")
brusboxtext.place(x=1,y=85,width=56,height=40)
pen_size=Spinbox(toolbar,from_=1,to=512,width=4)
pen_size.place(x=1,y=125,width=55,height=20)

#Toolbar logo
sdhtoolpng=PhotoImage(file='resources/paint/logobar.png')
sdhtool=Label(toolbar,anchor=W,bg="#ECE9D6",width=40,image=sdhtoolpng)
sdhtool.place(x=10,y=200,width=40,height=188)

#Titleframe
titleframe = Frame (window,bg="#ECE9D6",width=1080,height=1080)
titleframe.pack()

def select_shade(shadez):
    global chosenshade
    chosenshade=allcolors[shadez]
    global eraser
    if chosenshade ==shadeswhite:
        eraser="black"
    else:
        eraser = "white"
    global canvas
    canvas.configure(bg=eraser)
    #Color Buttons
    i=j=0
    for color in chosenshade:
        Button(color_frame,bd=3,bg=color,relief=SUNKEN,width=1,height=1,command=lambda col = color:select_color(col) ).grid(row=j,column=i,padx=1)
        i=i+1
        if i%45==0:
            j=j+1
            i=0
    global pen_color
    pen_color = chosenshade[0]
    titleframe.destroy()

def canvaschange(event):
    if(n.get())=="256x256":
        canvaw=256;canvah=256
        print (str(canvaw) + ' ' + str(canvah))        
    elif (n.get())=="512x256":
        canvaw=512;canvah=256 
        print (str(canvaw) + ' ' + str(canvah))
    elif (n.get())=="256x512":
        canvaw=256;canvah=512
        print (str(canvaw) + ' ' + str(canvah))
    else:
        canvaw=512;canvah=512  
        print (str(canvaw) + ' ' + str(canvah)) 
    canvas.configure(height=canvah,width=canvaw)
    

titleimg = PhotoImage(file='resources/title/logo.png')
logo = Label(titleframe,image=titleimg,bg="#ECE9D6")
logo.place(x=220,y=32)

vl2mtitleimg = PhotoImage(file='resources/title/logovl2m.png')
logovl2m = Label(titleframe,image=vl2mtitleimg,bg="#ECE9D6")
logovl2m.place(x=715,y=540)

colsframe = LabelFrame(titleframe,relief=RIDGE ,bg="#ECE9D6",height=380,width=900,text="Choose color",font=(32))
colsframe.place(x=8,y=100)

n = tk.StringVar()
Comboframe = LabelFrame(titleframe,relief=RIDGE ,bg="#ECE9D6",height=50,width=200,text="Choose your canvas size",font=(16))
Comboframe.place(x=8,y=500)
Combo = ttk.Combobox(titleframe,state="readonly", textvariable = n)
Combo['values'] = ("256x256", "512x512", "512x256", "256x512")
Combo.place(x=15,y=520)
Combo.current(1)

Combo.bind('<<ComboboxSelected>>', canvaschange)
i=j=0
for shaders in allbars:
    Button(colsframe,bd=3,bg="#ECE9D6",relief=RAISED,image=shaders,command=lambda shadez=(allbars.index(shaders)):select_shade(shadez)).place(x=2+i*155,y=j*120)
    i=i+1
    if i%6==0:
        j=j+1
        i=0      
window.mainloop()