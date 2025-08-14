import pyttsx3 #for TTS
import PyPDF2 #for extracting texts from a pdf
from tkinter.filedialog import *


book=askopenfilename() #this basically gives an explorer ui to open whatever file you need
pdfreader= PyPDF2.PdfReader(book)
pages = len(pdfreader.pages) #extract the no of pages 



#a for loop till the end of them no of pages
for num in range(0, pages):
    page=pdfreader.pages[num]#opens or selects a particular page on iteration
    text=page.extract_text()#extract the texts in that page
    player=pyttsx3.init()#initialize the tts player
    player.say(text)
    player.runAndWait()
