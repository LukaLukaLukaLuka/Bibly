import customtkinter as ctk
from PIL import Image
from random import choice
# CTK Setup
app = ctk.CTk()
app.geometry("1800x900")
app.title("Bibly")
ctk.set_appearance_mode("dark")
# Images
angry_png = Image.open("Assets/Angry.png")
angry_img = ctk.CTkImage(dark_image=angry_png, light_image=angry_png, size=(50, 50))

faithful_png = Image.open("Assets/Faithful.png")
faithful_img = ctk.CTkImage(dark_image=faithful_png, light_image=faithful_png, size=(50, 50))

anxious_png = Image.open("Assets/Anxious.png")
anxious_img = ctk.CTkImage(dark_image=anxious_png, light_image=anxious_png, size=(50, 50))

lightmode_png = Image.open("Assets/Lightmode.png").resize((200,200))
darkmode_png = Image.open("Assets/Darkmode.png").resize((200,200))
colormode_img = ctk.CTkImage(dark_image=lightmode_png, light_image=darkmode_png, size=(50, 50))
# Lists
angerlist = [
    "Ephesians 4:26-27",
    "James 1:19-20",
    "Proverbs 15:1",
    "Psalm 37:8",
    "Colossians 3:8",
    "Proverbs 16:32",
    "Ecclesiastes 7:9",
    "Proverbs 29:11",
    "James 1:20",
    "Psalm 103:8"
]

faithlist = [
    "Hebrews 11:1",
    "Isaiah 40:31",
    "2 Corinthians 5:7",
    "Psalm 46:10",
    "Romans 1:17",
    "Romans 10:17",
    "Psalm 56:3",
    "Mark 11:22-24",
    "Joshua 1:9",
    "2 Timothy 4:7"
]

anxiouslist = [
    "Philippians 4:6-7",
    "Matthew 6:34",
    "1 Peter 5:7",
    "John 14:27",
    "Psalm 34:4",
    "Psalm 55:22",
    "Proverbs 12:25",
    "Isaiah 41:10",
    "Psalm 94:19",
    "Deuteronomy 31:6"
]
# Function to update the verse
def generateangerverse():verse_label.configure(text=choice(angerlist))
def generatefaithfulverse():verse_label.configure(text=choice(faithlist))
def generateanxiousverse():verse_label.configure(text=choice(anxiouslist))
def switchmode():
    ctk.set_appearance_mode("light" if ctk.get_appearance_mode()=="Dark" else "dark")
# Configure grid rows/columns
app.grid_rowconfigure(0, weight=0)  # titlebar
app.grid_rowconfigure(1, weight=0)  # verse frame
app.grid_rowconfigure(2, weight=1)  # emotions frame
app.grid_columnconfigure(0, weight=1)

# Titlebar frame
titlebar = ctk.CTkFrame(app, height=100)
titlebar.grid(row=0, column=0, sticky="ew")
titlebar.grid_propagate(False)

# Emotions frame (bottom, fixed)
emotions = ctk.CTkFrame(app, height=80, width=480)
emotions.grid(row=2, column=0, pady=20)
emotions.grid_propagate(False)

# Label inside verses frame with placeholder text
verse_label = ctk.CTkLabel(app, text="__________", font=("Calibri", 50))
verse_label.place(x=760, y=300)  

# Titlebar widgets
title = ctk.CTkLabel(titlebar, text="BIBLY", font=("Comic Sans MS", 40))
title.pack(padx=10, pady=10, anchor="n")
mode = ctk.CTkButton(titlebar, text="", command=switchmode, image=colormode_img)
mode.place(x=1650, y=10)
# Buttons inside emotions frame
angry = ctk.CTkButton(emotions, text="", command=generateangerverse, image=angry_img)
angry.grid(row=0, column=0, padx=10, pady=10)
faithful = ctk.CTkButton(emotions, text="", command=generatefaithfulverse, image=faithful_img)
faithful.grid(row=0, column=1, padx=10, pady=10)
anxious = ctk.CTkButton(emotions, text="", command=generateanxiousverse, image=anxious_img)
anxious.grid(row=0, column=2, padx=10, pady=10)
# Emotionlabel
emlabel = ctk.CTkLabel(app, text="Angry     Faithful     Anxious", font=("Calibri", 40))
emlabel.place(x=690, y=400)
# Mainloop
app.mainloop()