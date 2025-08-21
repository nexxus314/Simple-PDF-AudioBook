import pyttsx3 #for TTS
import PyPDF2 #for extracting texts from a pdf
from tkinter.filedialog import *


book=askopenfilename() #this basically gives an explorer ui to open whatever file you need
pdfreader= PyPDF2.PdfReader(book)
pages = len(pdfreader.pages) #extract the no of pages 

engine=pyttsx3.init()#initialize the tts player
voices= engine.getProperty('voices')#use the voices property to change the voice
engine.setProperty('voice',voices[1].id)#change the voice to female (1)
rate=engine.getProperty('rate')#change the talking speed 
engine.setProperty('rate',rate-50)#reduce the talking speed by 50


#a for loop till the end of them no of pages
for num in range(0, pages):
    page=pdfreader.pages[num]#opens or selects a particular page on iteration
    text=page.extract_text()#extract the texts in that page
    if text:                #only read if there is text condition
        engine.say(text)

engine.runAndWait()
    


