import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import requests
from io import BytesIO

# Lista de cards (simulando as imagens e textos do HTML)
cards_data = [
    {"img": "https://picsum.photos/300/150?1", "title": "Card One", "desc": "Beautiful design for card one."},
    {"img": "https://picsum.photos/300/150?2", "title": "Card Two", "desc": "Beautiful design for card two."},
    {"img": "https://picsum.photos/300/150?3", "title": "Card Three", "desc": "Beautiful design for card three."},
    {"img": "https://picsum.photos/300/150?4", "title": "Card Four", "desc": "Beautiful design for card four."},
    {"img": "https://picsum.photos/300/150?5", "title": "Card Five", "desc": "Beautiful design for card five."},
    {"img": "https://picsum.photos/300/150?6", "title": "Card Six", "desc": "Beautiful design for card six."},
]

class CardCarousel(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Modern Card Carousel - Python")
        self.geometry("800x500")
        self.configure(bg="#f0f4f8")

        self.index = 0
        self.total = len(cards_data)

        # Frame principal
        self.container = tk.Frame(self, bg="#f0f4f8")
        self.container.pack(expand=True, fill="both", pady=30)

        # Botão prev
        self.prev_btn = tk.Button(
            self.container, text="❮", font=("Arial", 18, "bold"),
            bg="#3f51b5", fg="white", relief="flat",
            command=self.show_prev, width=3, height=1
        )
        self.prev_btn.grid(row=0, column=0, sticky="e", padx=10)

        # Área do card
        self.card_frame = tk.Frame(self.container, bg="#ffffff", bd=0, relief="flat")
        self.card_frame.grid(row=0, column=1, padx=20)

        # Conteúdo do card
        self.img_label = tk.Label(self.card_frame, bg="white")
        self.img_label.pack(pady=10)

        self.title_label = tk.Label(self.card_frame, text="", font=("Arial", 16, "bold"), bg="white", fg="#333")
        self.title_label.pack(pady=(5, 2))

        self.desc_label = tk.Label(self.card_frame, text="", font=("Arial", 12), bg="white", fg="#666", wraplength=300)
        self.desc_label.pack(pady=(0, 10))

        # Botão next
        self.next_btn = tk.Button(
            self.container, text="❯", font=("Arial", 18, "bold"),
            bg="#3f51b5", fg="white", relief="flat",
            command=self.show_next, width=3, height=1
        )
        self.next_btn.grid(row=0, column=2, sticky="w", padx=10)

        # Mostrar o primeiro card
        self.show_card()

    def load_image(self, url, size=(300, 150)):
        try:
            response = requests.get(url)
            img_data = Image.open(BytesIO(response.content))
            img_data = img_data.resize(size, Image.LANCZOS)
            return ImageTk.PhotoImage(img_data)
        except Exception as e:
            print("Erro carregando imagem:", e)
            return None

    def show_card(self):
        data = cards_data[self.index]
        img = self.load_image(data["img"])
        if img:
            self.img_label.config(image=img)
            self.img_label.image = img
        self.title_label.config(text=data["title"])
        self.desc_label.config(text=data["desc"])

    def show_next(self):
        self.index = (self.index + 1) % self.total
        self.show_card()

    def show_prev(self):
        self.index = (self.index - 1 + self.total) % self.total
        self.show_card()

if __name__ == "__main__":
    app = CardCarousel()
    app.mainloop()
