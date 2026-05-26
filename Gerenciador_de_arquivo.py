import os
import shutil
from collections import Counter


dir = input("Enter the director: ")

dirlist = os.listdir(dir)
address=os.getcwd()

lista=[]

dicr={
    "Image Files": (".png", ".jpg", ".avif",".jpeg"),
    "Web": (".html",),
    "Programming Files": (".c", ".py"),
    "Text Files": (".txt", ".pdf"),
    "Music Files": (".mp3", ".wav"),
    "Video Files": (".mp4", ".avi", ".mkv"),
    "Other Files": ()
}

os.chdir(dir)

for file in dirlist:
    
    for key in dicr:
        for doctype in dicr[key]:
            if file.endswith(doctype):

                if not os.path.isdir(key):    
                    os.mkdir(key)   
                try:  
                    lista.append(doctype)
                    
                    shutil.move(file, key)
                    
                except (shutil.Error, FileNotFoundError):
                    pass 


dirlist = os.listdir(dir)

for file in dirlist:
   if os.path.isfile(file):
        
        if not os.path.isdir("Other Files"):    
            os.mkdir("Other Files")   
        try:  
            lista.append("Other Files")
            shutil.move(file, "Other Files")
        except (shutil.Error, FileNotFoundError):
            pass
       
os.chdir(address)       

dic_lista=Counter(lista)    

for key, value in dic_lista.items():
    print(f"The {key} was moved {value} times")










