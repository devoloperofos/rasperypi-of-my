import tkinter as tk
from tkinter import scrolledtext
import os
import platform
import sys
import urllib.request
import re

# 1. Hoofdscherm (De Monitor)
root = tk.Tk()
root.title("Raspberry Pi OS - Ultimate Network Edition v12.0")
root.geometry("800x600")
root.configure(bg="#8A1538") # Raspberry Pi Rood
root.resizable(False, False)

# Systeemstatussen
wifi_connected = False
score = 0
snake_direction = "Right"
snake_body = [(100, 100), (90, 100), (80, 100)]
game_running = False

desktop_area = tk.Frame(root, bg="#8A1538")
desktop_area.pack(fill="both", expand=True)

app_panel = tk.Frame(desktop_area, bg="#F2F2F2", bd=2, relief="groove")

def sluit_app():
    global game_running
    game_running = False
    app_panel.place_forget()

def open_app_venster(titel):
    global game_running
    game_running = False
    app_panel.place(x=160, y=50, width=610, height=480)
    for widget in app_panel.winfo_children():
        widget.destroy()
    
    balk = tk.Frame(app_panel, bg="#1A1A1A", height=30)
    balk.pack(fill="x")
    tk.Label(balk, text="  " + titel, bg="#1A1A1A", fg="white", font=("Arial", 10, "bold")).pack(side="left")
    tk.Button(balk, text=" X ", command=sluit_app, bg="#DE1A4B", fg="white", bd=0, font=("Arial", 9, "bold")).pack(side="right", padx=5)

# ----------------- APP 1: WIFI CONNECT -----------------
def open_wifi():
    open_app_venster("WiFi Connection Manager")
    tk.Label(app_panel, text="\n📶 DRAADLOZE NETWERKEN:", bg="#F2F2F2", font=("Arial", 11, "bold")).pack()
    
    net_list = tk.Listbox(app_panel, height=4)
    net_list.pack(fill="x", padx=40, pady=5)
    net_list.insert(tk.END, " 🔒 Thuis_WiFi_5G (Uitstekend)")
    net_list.insert(tk.END, " 🔒 Buurman_Gast (Zwak)")
    
    tk.Label(app_panel, text="Wachtwoord:", bg="#F2F2F2").pack()
    ww = tk.Entry(app_panel, show="*", width=25)
    ww.pack(pady=5)
    
    lbl_st = tk.Label(app_panel, text="Status: Offline ❌", fg="red", bg="#F2F2F2", font=("Arial", 10, "bold"))
    lbl_st.pack(pady=5)
    
    def verbind():
        global wifi_connected
        if ww.get() != "":
            wifi_connected = True
            lbl_st.config(text="✓ Verbonden met Thuis_WiFi_5G!", fg="green")
            wifi_indicator.config(text="📶 Online", fg="#00FF00")
    tk.Button(app_panel, text=" Verbinden ", command=verbind, bg="#4CAF50", fg="white").pack(pady=5)

# ----------------- APP 2: BROWSER MET ECHT INTERNET -----------------
def open_browser():
    open_app_venster("Mozilla Firefox (Echt Internet)")
    if not wifi_connected:
        tk.Label(app_panel, text="\n\n⚠️ GEEN INTERNET\nVerbind eerst met de WiFi-app!", fg="red", bg="#F2F2F2", font=("Arial", 12, "bold")).pack()
        return
        
    bar = tk.Frame(app_panel, bg="#FF9416", pady=5)
    bar.pack(fill="x")
    tk.Label(bar, text=" URL/Zoekterm: ", bg="#FF9416", fg="white").pack(side="left", padx=5)
    invoer = tk.Entry(bar, width=35)
    invoer.pack(side="left", padx=5)
    invoer.insert(0, "https://google.com")
    
    scherm = scrolledtext.ScrolledText(app_panel, bg="white", fg="black", font=("Courier", 9))
    scherm.pack(fill="both", expand=True, padx=10, pady=10)

    def surf():
        url = invoer.get().strip()
        scherm.delete("1.0", tk.END)
        scherm.insert(tk.END, "Data ophalen van het echte internet...\n\n")
        root.update()
        if not url.startswith("http"):
            url = "https://google.com/search?q=" + url.replace(" ", "+")
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=5) as resp:
                html = resp.read().decode('utf-8', errors='ignore')
            txt = re.sub('<[^<]+?>', '', html)
            txt = os.linesep.join([l for l in txt.splitlines() if l.strip()])
            scherm.insert(tk.END, "--- LIVE WEBPAGINA INHOUD ---\n\n" + txt[:4000])
        except Exception as e:
            scherm.insert(tk.END, "Fout bij laden: " + str(e))
            
    tk.Button(bar, text=" Ga ", command=surf, bg="#0060DF", fg="white").pack(side="left", padx=5)

# ----------------- APP 3: REKENMACHINE -----------------
def open_calc():
    open_app_venster("Rekenmachine")
    inv = tk.Entry(app_panel, width=30, font=("Arial", 12), justify="right")
    inv.pack(pady=10, padx=20)
    
    lbl_res = tk.Label(app_panel, text="Resultaat: ", bg="#F2F2F2", font=("Arial", 11, "bold"))
    lbl_res.pack(pady=5)
    
    def bereken():
        try:
            lbl_res.config(text="Resultaat: " + str(eval(inv.get())), fg="green")
        except:
            lbl_res.config(text="Fout in som!", fg="red")
            
    tk.Button(app_panel, text=" Bereken (=) ", command=bereken, bg="#0078D7", fg="white").pack(pady=5)

# ----------------- APP 4: RETRO SNAKE GAME -----------------
def open_game():
    global snake_body, snake_direction, game_running, score
    open_app_venster("Snake Game")
    score = 0
    snake_direction = "Right"
    snake_body = [(100, 100), (90, 100), (80, 100)]
    game_running = True
    
    canvas = tk.Canvas(app_panel, width=400, height=300, bg="black")
    canvas.pack(pady=5)
    
    lbl_s = tk.Label(app_panel, text="SCORE: 0", bg="#F2F2F2", font=("Arial", 11, "bold"))
    lbl_s.pack()
    
    def game_loop():
        global game_running, score
        if not game_running: return
        canvas.delete("all")
        
        # Beweeg slang
        kop_x, kop_y = snake_body[0]
        if snake_direction == "Right": kop_x += 10
        elif snake_direction == "Left": kop_x -= 10
        elif snake_direction == "Up": kop_y -= 10
        elif snake_direction == "Down": kop_y += 10
        
        snake_body.insert(0, (kop_x, kop_y))
        snake_body.pop()
        
        # Teken slang
        for x, y in snake_body:
            canvas.create_rectangle(x, y, x+10, y+10, fill="green")
            
        score += 1
        lbl_s.config(text="SCORE: " + str(score))
        
        # Randcontrole
        if kop_x < 0 or kop_x > 390 or kop_y < 0 or kop_y > 290:
            game_running = False
            canvas.create_text(200, 150, text="GAME OVER", fill="red", font=("Arial", 20, "bold"))
            return
            
        root.after(150, game_loop)

    def stuur(d):
        global snake_direction
        snake_direction = d
        
    btn_fr = tk.Frame(app_panel, bg="#F2F2F2")
    btn_fr.pack()
    tk.Button(btn_fr, text="▲", command=lambda: stuur("Up"), width=3).grid(row=0, column=1)
    tk.Button(btn_fr, text="◀", command=lambda: stuur("Left"), width=3).grid(row=1, column=0)
    tk.Button(btn_fr, text="▶", command=lambda: stuur("Right"), width=3).grid(row=1, column=2)
    tk.Button(btn_fr, text="▼", command=lambda: stuur("Down"), width=3).grid(row=2, column=1)
    
    game_loop()

# ----------------- OVERIGE STANDAARD APPS -----------------
def open_kladblok():
    open_app_venster("Kladblok Pro")
    txt = scrolledtext.ScrolledText(app_panel, bg="white", fg="black")
    txt.pack(fill="both", expand=True, padx=5, pady=5)
    lbl_i = tk.Label(app_panel, text="Typ je tekst...", bg="#F2F2F2")
    lbl_i.pack(side="bottom")
    def opslaan():
        with open("Mijn_OS_Tekst.txt", "w") as f: f.write(txt.get("1.0", tk.END))
        lbl_i.config(text="✓ Opgeslagen als 'Mijn_OS_Tekst.txt'", fg="green")
    tk.Button(app_panel, text=" Opslaan ", command=opslaan, bg="#4CAF50", fg="white").pack(pady=2)

def open_hardware():
    open_app_venster("Hardware Monitor")
    box = tk.Frame(app_panel, bg="white", bd=1, relief="sunken", padx=10, pady=10)
    box.pack(fill="both", expand=True, padx=20, pady=20)
    tk.Label(box, text="[CPU]: " + platform.processor(), bg="white", font=("Courier", 10)).pack(anchor="w", pady=2)
    tk.Label(box, text="[SYSTEM]: " + platform.system() + " " + platform.release(), bg="white", font=("Courier", 10)).pack(anchor="w", pady=2)

def open_files():
    open_app_venster("File Manager")
    lijst = tk.Listbox(app_panel, bg="white")
    lijst.pack(fill="both", expand=True, padx=10, pady=10)
    for b in os.listdir("."): lijst.insert(tk.END, " 📄 " + b)

# ----------------- TAAKBALK & BUREAUBLAD -----------------
taakbalk = tk.Frame(desktop_area, bg="#1A1A1A", height=35)
taakbalk.pack(side="top", fill="x")

start_btn = tk.Menubutton(taakbalk, text=" 🍓 Menu ", bg="#1A1A1A", fg="#DE1A4B", font=("Arial", 10, "bold"))
start_btn.pack(side="left", padx=5)
pi_menu = tk.Menu(start_btn, tearoff=0, bg="#2A2A2A", fg="white")
pi_menu.add_command(label="Firefox Browser", command=open_browser)
pi_menu.add_command(label="WiFi Connect", command=open_wifi)
pi_menu.add_command(label="Snake Game", command=open_game)
pi_menu.add_command(label="Rekenmachine", command=open_calc)
pi_menu.add_separator()
pi_menu.add_command(label="Systeem Afsluiten", command=root.quit)
start_btn.config(menu=pi_menu)

wifi_indicator = tk.Label(taakbalk, text="📶 Offline", bg="#1A1A1A", fg="red", font=("Arial", 9, "bold"))
wifi_indicator.pack(side="right", padx=15)
tk.Label(taakbalk, text="⏰ 21:55 ", bg="#1A1A1A", fg="white", font=("Arial", 9, "bold")).pack(side="right")

# Desktop Snelkoppelingen
apps = [("🌐\nFirefox\nBrowser", open_browser), ("📶\nWiFi\nConnect", open_wifi), 
        ("📝\nKladblok\nPro", open_kladblok), ("⚙️\nHardware\nMonitor", open_hardware),
        ("📁\nFile\nManager", open_files), ("🧮\nReken-\nmachine", open_calc), ("🐍\nSnake\nGame", open_game)]

for i, (tekst, actie) in enumerate(apps):
    tk.Button(desktop_area, text=tekst, command=actie, bg="#8A1538", fg="white", bd=0, font=("Arial", 9, "bold"), activebackground="#8A1538").place(x=25, y=45 + (i*72), width=95)

root.mainloop()





