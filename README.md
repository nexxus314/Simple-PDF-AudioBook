# Simple-PDF-AudioBook

I needed a TTS (text-to-speech) tool to read out my notes while I was working—so I built this because I'm lazy. My fault.

---

##  What It Does
A simple Python script that:
- Opens a PDF file via a file dialog.
- Reads each page in order using **PyPDF2**.
- Speaks the text aloud using **pyttsx3**.

---

##  Requirements

Install the necessary packages via pip:

```bash
pip install pyttsx3 PyPDF2
```

---

##  How to Use

1. Clone the repo:
   ```bash
   git clone https://github.com/nexxus314/Simple-PDF-AudioBook.git
   cd Simple-PDF-AudioBook
   ```

2. Run the script:
   ```bash
   python main.py
   ```

3. A file dialog will appear—select the PDF you want to be read aloud.  
4. Sit back and let it narrate the document page by page.

---

##  Future Enhancements

- Add the ability to pause, resume, or stop playback
- Support voice speed and voice options customization
- Add ability to export audio to MP3, rather than just reading aloud

---

##  Notes

- Works on any standard PDF—but may struggle with scanned documents (OCR required).
- Speaks continuously from one page to the next using the default voice settings.

---

Made with 🐍 and a bit too much laziness.
