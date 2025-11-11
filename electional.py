import psutil
import time
import csv
from datetime import datetime
import tkinter as tk
from threading import Thread
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

# ======= CONFIG =======
LOG_FILE = 'system_log.csv'
REFRESH_INTERVAL = 1  # secondes

# ======= LOGIQUE =======
running = False
cpu_data, ram_data, disk_data, time_data = [], [], [], []


def monitor_system():
    global running
    start_time = time.time()

    # Fichier CSV
    with open(LOG_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Timestamp', 'CPU (%)', 'RAM (%)', 'Disk (%)', 'Session Duration (s)'])

        while running:
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent
            disk = psutil.disk_usage('/').percent
            duration = round(time.time() - start_time, 2)

            # Enregistrer dans le CSV
            writer.writerow([timestamp, cpu, ram, disk, duration])
            file.flush()

            # Mettre à jour les labels
            cpu_label.config(text=f"CPU: {cpu}%")
            ram_label.config(text=f"RAM: {ram}%")
            disk_label.config(text=f"DISK: {disk}%")
            session_label.config(text=f"Session: {duration}s")

            # Ajouter aux données graphiques
            cpu_data.append(cpu)
            ram_data.append(ram)
            disk_data.append(disk)
            time_data.append(duration)

            # Mise à jour des graphes
            update_graph()

            time.sleep(REFRESH_INTERVAL)


def start_monitoring():
    global running
    running = True
    Thread(target=monitor_system, daemon=True).start()


def stop_monitoring():
    global running
    running = False


# ======= INTERFACE =======
window = tk.Tk()
window.title("🔍 System Performance Monitor")
window.geometry("800x700")

# --- Labels de texte ---
cpu_label = tk.Label(window, text="CPU: 0%", font=("Arial", 14))
cpu_label.pack(pady=5)
ram_label = tk.Label(window, text="RAM: 0%", font=("Arial", 14))
ram_label.pack(pady=5)
disk_label = tk.Label(window, text="DISK: 0%", font=("Arial", 14))
disk_label.pack(pady=5)
session_label = tk.Label(window, text="Session: 0s", font=("Arial", 14))
session_label.pack(pady=5)

# --- Boutons ---
btn_frame = tk.Frame(window)
btn_frame.pack(pady=10)
tk.Button(btn_frame, text="▶ Start Monitoring", bg="green", fg="white", font=("Arial", 12),
          command=start_monitoring).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="⏹ Stop Monitoring", bg="red", fg="white", font=("Arial", 12), command=stop_monitoring).grid(
    row=0, column=1, padx=10)

# --- Graphique Matplotlib ---
fig = Figure(figsize=(8, 4), dpi=100)
ax = fig.add_subplot(111)
ax.set_title("Performance System (CPU / RAM / DISK)")
ax.set_xlabel("Durée (s)")
ax.set_ylabel("Utilisation (%)")

cpu_line, = ax.plot([], [], label='CPU (%)', color='tab:red')
ram_line, = ax.plot([], [], label='RAM (%)', color='tab:blue')
disk_line, = ax.plot([], [], label='Disk (%)', color='tab:green')
ax.legend(loc='upper right')
ax.set_ylim(0, 100)

canvas = FigureCanvasTkAgg(fig, master=window)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


# ======= MISE À JOUR DES GRAPHES =======
def update_graph():
    cpu_line.set_data(time_data, cpu_data)
    ram_line.set_data(time_data, ram_data)
    disk_line.set_data(time_data, disk_data)

    if len(time_data) > 50:
        ax.set_xlim(time_data[-50], time_data[-1])  # Zoom sur les 50 dernières secondes
    else:
        ax.set_xlim(0, max(10, len(time_data)))

    ax.figure.canvas.draw()


# ======= MAINLOOP =======
window.mainloop()
