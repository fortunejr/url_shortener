import tkinter as tk
from models import create_tables
from shortener import shorten_url
import threading
from redirect_server import run_redirect_server

# Ensure database tables exist when app starts
create_tables()
from database import get_connection
from datetime import datetime
import webbrowser   

from analytics_utils import run_analytics

from visualizations import show_static_plot, show_interactive_plot

current_short_code = None


# Create main application window
app = tk.Tk()
app.title("URL Shortener Desktop Application")
app.geometry("500x300")

# -------------------------
# GUI COMPONENTS
# -------------------------

# Title label
title_label = tk.Label(
    app,
    text="URL Shortener with Click Analytics",
    font=("Arial", 14, "bold")
)
title_label.pack(pady=10)

# Instruction label
instruction_label = tk.Label(
    app,
    text="Enter a long URL to shorten:"
)
instruction_label.pack()

# Input field for long URL
url_entry = tk.Entry(app, width=60)
url_entry.pack(pady=5)

# Result label (will display short code)
result_label = tk.Label(
    app,
    text="",
    fg="blue"
)
result_label.pack(pady=10)

# -------------------------
# FUNCTIONS
# -------------------------

def handle_shorten():
    global current_short_code

    long_url = url_entry.get()

    if long_url.strip() == "":
        result_label.config(text="Please enter a valid URL")
        return

    short_code = shorten_url(long_url)
    current_short_code = short_code

    redirect_link = f"http://localhost:8000/{short_code}"
    result_label.config(text=f"Short link: {redirect_link}")

def copy_to_clipboard():
    if not current_short_code:
        result_label.config(text="Nothing to copy yet")
        return

    redirect_link = f"http://localhost:8000/{current_short_code}"

    app.clipboard_clear()
    app.clipboard_append(redirect_link)
    app.update()

    result_label.config(text="Short link copied to clipboard")


def handle_open():
    """
    Logs a click and opens the original URL in the browser.
    """
    short_code_text = result_label.cget("text")

    if "Short code generated:" not in short_code_text:
        result_label.config(text="No short code available to open")
        return

    short_code = short_code_text.split(": ")[1]

    conn = get_connection()
    cursor = conn.cursor()

    # Fetch original URL
    cursor.execute(
        "SELECT original_url FROM short_urls WHERE short_code = ?",
        (short_code,)
    )
    result = cursor.fetchone()

    if not result:
        result_label.config(text="Short URL not found")
        conn.close()
        return

    original_url = result[0]

    # Log click
    cursor.execute(
        "INSERT INTO clicks (short_code, timestamp, ip_address, user_agent) VALUES (?, ?, ?, ?)",
        (short_code, datetime.now().isoformat(), "127.0.0.1", "Desktop-App")
    )

    conn.commit()
    conn.close()

    # Open browser
    webbrowser.open(original_url)

# -------------------------
# BUTTONS
# -------------------------

shorten_button = tk.Button(
    app,
    text="Shorten URL",
    command=handle_shorten
)
shorten_button.pack(pady=5)
open_button = tk.Button(
    app,
    text="Open Short URL",
    command=handle_open
)
open_button.pack(pady=5)
copy_button = tk.Button(
    app,
    text="Copy Short Link",
    command=copy_to_clipboard
)
copy_button.pack(pady=5)

analytics_button = tk.Button(
    app,
    text="Run Analytics (Console)",
    command=run_analytics
)
analytics_button.pack(pady=5)
static_plot_button = tk.Button(
    app,
    text="Show Static Plot",
    command=show_static_plot
)
static_plot_button.pack(pady=5)

interactive_plot_button = tk.Button(
    app,
    text="Show Interactive Plot",
    command=show_interactive_plot
)
interactive_plot_button.pack(pady=5)

server_thread = threading.Thread(target=run_redirect_server, daemon=True)
server_thread.start()

# Start the GUI event loop
app.mainloop()
