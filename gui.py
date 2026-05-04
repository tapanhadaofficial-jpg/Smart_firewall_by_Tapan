import tkinter as tk
from tkinter import scrolledtext
from PIL import Image, ImageTk
from scanner import run_scan
from monitor import monitor_connections


monitoring = False

# ---------------- FUNCTIONS ---------------- #

def scan_ports():
    ports_box.delete(1.0, tk.END)
    ports = run_scan()
    for p in ports:
        ports_box.insert(tk.END, f"Port {p} OPEN\n")

def update_monitor():
    global monitoring
    if not monitoring:
        return

    normal_box.delete(1.0, tk.END)
    suspicious_box.delete(1.0, tk.END)
    blocked_box.delete(1.0, tk.END)

    normal, suspicious, blocked = monitor_connections()

    for ip, count in normal.items():
        normal_box.insert(tk.END, f"{ip} → {count}\n", "green")

    if suspicious:
        status_label.config(text="⚠ UNDER ATTACK", fg="red")
        for ip, count in suspicious.items():
            suspicious_box.insert(tk.END, f"{ip} → {count}\n", "red")
    else:
        status_label.config(text="✔ SECURE", fg="lightgreen")

    for ip in blocked:
        blocked_box.insert(tk.END, f"{ip}\n", "orange")

    root.after(5000, update_monitor)

def start_monitor():
    global monitoring
    monitoring = True
    update_monitor()

def stop_monitor():
    global monitoring
    monitoring = False


def neon_text(parent, text, size, x, y):
    # glow layers (background glow)
    for i in range(1, 5):
        lbl = tk.Label(parent,
                       text=text,
                       font=("Goblin", size, "bold"),
                       fg="#00ffcc",
                       bg="#020617")
        lbl.place(x=x-i, y=y-i)

    # main sharp text
    main = tk.Label(parent,
                    text=text,
                    font=("Goblin", size, "bold"),
                    fg="white",
                    bg="#020617")
    main.place(x=x, y=y)

def create_panel(parent, title_text):
    frame = tk.Frame(parent, bg="#0f172a", bd=2)

    label = tk.Label(frame,
                     text=title_text,
                     font=("Goblin", 11, "bold"),
                     fg="#00ffcc",
                     bg="#0f172a")
    label.pack(pady=5)

    box = scrolledtext.ScrolledText(frame,
                                    width=35,
                                    height=15,
                                    bg="#020617",
                                    fg="white",
                                    insertbackground="white")
    box.pack()

    return frame, box
import subprocess

def reset_firewall():
    print("[*] Resetting firewall rules...")

    # delete only rules created by our tool
    subprocess.run('netsh advfirewall firewall delete rule name="Block"', shell=True)

    # clear UI
    blocked_box.delete(1.0, tk.END)

    status_label.config(text="✔ RESET DONE", fg="yellow")

# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Smart Firewall")
root.geometry("1100x650")
root.configure(bg="#020617")

#neon text effect
neon_text(root, "SMART FIREWALL SYSTEM", 26, 280, 10)# dark background

# LOGO
try:
    img = Image.open("logo.png")
    img = img.resize((80, 80))
    logo = ImageTk.PhotoImage(img)
    logo_label = tk.Label(root, image=logo, bg="#0f172a")
    logo_label.pack()
except:
    pass  # skip if no logo

# TITLE
title = tk.Label(root, text="SMART FIREWALL SYSTEM",
                 font=("Goblin", 20, "bold"),
                 fg="white", bg="#0f172a")
title.pack(pady=5)

status_label = tk.Label(root, text="✔ SECURE",
                        font=("Goblin", 14),
                        fg="lightgreen", bg="#0f172a")
status_label.pack()

# BUTTONS
frame = tk.Frame(root, bg="#0f172a")
frame.pack(pady=10)

btn_style = {"bg": "#1e293b", "fg": "white", "width": 15}

tk.Button(frame, text="Scan Ports", command=scan_ports, **btn_style).grid(row=0, column=0, padx=10)
tk.Button(frame, text="Start", command=start_monitor, **btn_style).grid(row=0, column=1, padx=10)
tk.Button(frame, text="Stop", command=stop_monitor, **btn_style).grid(row=0, column=2, padx=10)
tk.Button(frame, text="Reset", command=reset_firewall, **btn_style).grid(row=0, column=3, padx=10)

# PANELS
main_frame = tk.Frame(root, bg="#020617")
main_frame.pack(pady=10)

ports_frame, ports_box = create_panel(main_frame, "OPEN PORTS")
ports_frame.grid(row=0, column=0, padx=10)

normal_frame, normal_box = create_panel(main_frame, "NORMAL TRAFFIC")
normal_frame.grid(row=0, column=1, padx=10)

susp_frame, suspicious_box = create_panel(main_frame, "SUSPICIOUS")
susp_frame.grid(row=0, column=2, padx=10)

blocked_frame, blocked_box = create_panel(root, "BLOCKED IPS")
blocked_frame.pack(pady=10)

def create_box(parent, title_text):
    frame = tk.Frame(parent, bg="#1e293b", bd=2)
    label = tk.Label(frame, text=title_text, fg="white", bg="#1e293b")
    label.pack()
    box = scrolledtext.ScrolledText(frame, width=30, height=15,
                                    bg="#020617", fg="white")
    box.pack()
    return frame, box

ports_frame, ports_box = create_box(main_frame, "Open Ports")
ports_frame.grid(row=0, column=0, padx=10)

normal_frame, normal_box = create_box(main_frame, "Normal Traffic")
normal_frame.grid(row=0, column=1, padx=10)

susp_frame, suspicious_box = create_box(main_frame, "Suspicious Activity")
susp_frame.grid(row=0, column=2, padx=10)

blocked_frame, blocked_box = create_box(root, "Blocked IPs")
blocked_frame.pack(pady=10)

# COLORS
normal_box.tag_config("green", foreground="lightgreen")
suspicious_box.tag_config("red", foreground="red")
blocked_box.tag_config("orange", foreground="orange")

root.mainloop()