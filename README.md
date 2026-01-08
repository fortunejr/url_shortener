# URL Shortener with Click Analytics (Desktop Application)

## Overview

This project is a **desktop-based URL Shortener with Click Analytics** built using **Python and Tkinter**.  
It allows users to shorten long URLs, copy generated short links to the clipboard, and redirect to the original URLs via a lightweight local redirect service.  

The application also records click analytics such as timestamps, IP address, and user-agent, and performs data analysis using **Pandas** and **NumPy**, with both **static and interactive visualizations** using **Matplotlib** and **Plotly**.

This project was developed as an academic data-oriented software system and demonstrates GUI development, database design, analytics, and visualization in Python.

---

## Key Features

- Desktop graphical user interface built with Tkinter
- Generate short codes for long URLs
- Copy short links to clipboard
- Local redirect service for resolving short links
- Click tracking and logging:
  - Timestamp
  - IP address
  - User-agent
- Data analytics using Pandas and NumPy
- Static data visualization using Matplotlib
- Interactive data visualization using Plotly
- SQLite database for persistent storage
- Modular and well-structured Python codebase

---

## How the System Works

1. The user enters a long URL in the desktop application.
2. The system generates a unique short code and stores it in an SQLite database.
3. A short link in the form `http://localhost:8000/<short_code>` is generated.
4. The user copies the short link using the clipboard button.
5. When the short link is opened in a browser:
   - A lightweight local redirect server resolves the short code.
   - The original URL is retrieved and the user is redirected.
   - The click is logged in the database.
6. Analytics and visualizations can be generated from the stored click data.

---

## Technologies Used

- **Python 3**
- **Tkinter** – Desktop GUI
- **SQLite** – Local database
- **Pandas** – Data manipulation
- **NumPy** – Statistical analysis
- **Matplotlib** – Static plots
- **Plotly** – Interactive plots
- **HTTPServer** – Local redirect service

---

## Project Structure

