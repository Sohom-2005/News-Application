import requests
import io
import webbrowser
from tkinter import *
from urllib.request import urlopen, Request
from PIL import ImageTk, Image

class NewsApp:
    def __init__(self):

        self.data = requests.get(
            'https://newsapi.org/v2/top-headlines?country=us&apiKey=f1dfb297e88341a5a7ccf8806672d8ac'
        ).json()

        self.load_GUI()
        self.load_news(0)

        self.root.mainloop()

    def load_GUI(self):
        self.root = Tk()
        self.root.title('News Application')
        self.root.geometry('350x600')
        self.root.resizable(0, 0)
        self.root.configure(bg='#121212')

    def clear(self):
        for widget in self.root.pack_slaves():
            widget.destroy()

    def open_link(self, url):
        webbrowser.open(url)

    def load_news(self, idx):
        self.clear()

        # -------- IMAGE ----------
        img_URL = self.data['articles'][idx].get('urlToImage')

        if img_URL:
            try:
                req = Request(img_URL, headers={"User-Agent": "Mozilla/5.0"})
                raw_data = urlopen(req).read()
                img = Image.open(io.BytesIO(raw_data)).resize((350, 250))
                self.photo = ImageTk.PhotoImage(img)

                Label(self.root, image=self.photo, bg='#121212').pack()
            except:
                pass

        # -------- TITLE ----------
        heading = Label(
            self.root,
            text=self.data['articles'][idx]['title'],
            bg='#121212',
            fg='white',
            wraplength=330,
            justify='center',
            font=('Segoe UI', 14, 'bold')
        )
        heading.pack(pady=(12, 16))

        # -------- DESCRIPTION ----------
        description = self.data['articles'][idx].get('description') or "No description available."

        details = Label(
            self.root,
            text=description,
            bg='#121212',
            fg='#cccccc',
            wraplength=330,
            justify='center',
            font=('Segoe UI', 11)
        )
        details.pack(pady=(0, 20))

        # -------- BUTTON FRAME ----------
        frame = Frame(self.root, bg='#121212')
        frame.pack(side=BOTTOM, pady=20)

        btn_style = {
            "bg": "#1f1f1f",
            "fg": "white",
            "activebackground": "#333333",
            "activeforeground": "white",
            "relief": FLAT,
            "font": ("Segoe UI", 10),
            "width": 10,
            "height": 2
        }

        if idx != 0:
            Button(frame, text='Prev',
                   command=lambda: self.load_news(idx - 1),
                   **btn_style).pack(side=LEFT, padx=5)

        Button(frame, text='Read',
               command=lambda: self.open_link(self.data['articles'][idx]['url']),
               **btn_style).pack(side=LEFT, padx=5)

        if idx != len(self.data['articles']) - 1:
            Button(frame, text='Next',
                   command=lambda: self.load_news(idx + 1),
                   **btn_style).pack(side=LEFT, padx=5)


obj = NewsApp()
