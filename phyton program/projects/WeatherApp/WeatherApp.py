import requests
import json
import os
import tkinter as tk
from tkinter import messagebox, font
from PIL import Image, ImageTk

def speak(text):
    command = f'cscript //NoLogo speak.vbs "{text}"'
    os.system(command)

vbs_script = """
Dim sapi
Set sapi = CreateObject("SAPI.SpVoice")
For Each voice In sapi.GetVoices
    If InStr(voice.GetDescription, "Microsoft Zira") > 0 Then
        Set sapi.Voice = voice
        Exit For
    End If
Next
sapi.Speak WScript.Arguments(0)
"""
with open("speak.vbs", "w") as file:
    file.write(vbs_script)


def get_weather():
    city = city_entry.get().strip()  # Clean any extra spaces

    # Corrected URL without spaces
    url = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{city}?unitGroup=metric&key=VRN25KMGN3BPBYGDK44UCPGP4&contentType=json"

    loading_label.pack()

    try:
        # Try to request weather data from the API
        r = requests.get(url)
        r.raise_for_status()  # Raise exception for HTTP error codes

    except requests.exceptions.HTTPError as http_err:
        # If a 400 error occurs (like city not found), show custom message
        if r.status_code == 400:
            messagebox.showerror("Error", "This city is not in my database. Please give another city.")
            speak(" Sorry, This city is not in my database. please try another city.")
        else:
            messagebox.showerror("Error", f"Network error: {http_err}")
            speak("Network error. Please check your connection and try again.")
        loading_label.pack_forget()
        return

    except requests.RequestException as e:
        # Catch other request exceptions
        messagebox.showerror("Error", f"Network error: {e}")
        speak("Network error. Please check your connection and try again.")
        loading_label.pack_forget()
        return

    try:
        dic = r.json()  # Try to parse JSON response

    except json.JSONDecodeError:
        messagebox.showerror("Error", "This city is not in my database. Please give another city.")
        speak("Sorry, This city is not in my database. please try another city.")
        loading_label.pack_forget()
        return

    # If we get valid weather data, process it
    if "days" in dic and len(dic["days"]) > 0:
        current_day = dic["days"][0]
        temp_c = current_day["temp"]
        condition = current_day["conditions"]

        # Update label with temperature and condition
        result_label.config(text=f"The current temperature in {city} is {temp_c}°C\nCondition: {condition}",
                            font=("Helvetica", 16),  # Reduced font size for compact interface
                            bg="#e0f7fa",  # Set background to match overall theme
                            fg="black")  # Set text color for better visibility

        # Update the GUI to ensure the temperature and condition are shown before speaking
        root.update_idletasks()

        # Speak after displaying the result
        speak(f"The current temperature in {city} is {temp_c} degrees Celsius with {condition}")
    else:
        messagebox.showerror("Error", "Current weather data not found.")
        speak("Current weather data not found.")

    loading_label.pack_forget()


def on_closing():
    speak("Thank you Sir, If you need any help call me again. Goodbye.")
    root.destroy()


root = tk.Tk()
root.title("Weather Notifier")
root.geometry("900x700")  # Set custom window size for a smaller interface

# Load the background image
background_image = Image.open("background.png")
background_photo = ImageTk.PhotoImage(background_image.resize((900, 700), Image.Resampling.LANCZOS))

# Create a Label widget to display the background image
background_label = tk.Label(root, image=background_photo)
background_label.place(x=0, y=0, relwidth=1, relheight=1)  # Stretch to cover the entire window

root.configure(bg="#e0f7fa")  # Background color as fallback if image fails to load

title_font = font.Font(family="Helvetica", size=20, weight="bold")  # Reduced size for smaller window
label_font = font.Font(family="Helvetica", size=12)  # Reduced font size for labels

# Load the images for title bar and interface
title_image = Image.open("title_icon.png")
title_icon = ImageTk.PhotoImage(title_image)

interface_image = Image.open("interface_logo.png")

# Resize the interface logo to make it smaller
interface_image = interface_image.resize((250, 250), Image.Resampling.LANCZOS)  # Corrected resampling filter
interface_logo = ImageTk.PhotoImage(interface_image)

# Set the title bar icon
root.iconphoto(False, title_icon)

# Create a Label to display the interface logo
logo_label = tk.Label(root, image=interface_logo, bg="#e0f7fa")  # Set to background color
logo_label.pack(pady=10)  # Reduced padding for smaller interface

header_frame = tk.Frame(root, bg="#e0f7fa", bd=5)  # Set background to match overall theme
header_frame.pack(fill="x", pady=10)  # Reduced vertical padding for compact layout

welcome_label = tk.Label(header_frame, text="Welcome Sir, I am your Weather Notifier Nancy 2.0", font=title_font,
                         bg="#e0f7fa", fg="black")  # Set to background color
welcome_label.pack(pady=10)  # Reduced padding

input_frame = tk.Frame(root, bg="#e0f7fa", bd=0)  # Set background to match overall theme
input_frame.pack(pady=20)  # Reduced padding between input and header

city_label = tk.Label(input_frame, text="Enter the name of the city:", font=label_font, bg="#e0f7fa", fg="black")  # Set to background color
city_label.grid(row=0, column=0, padx=10, pady=10)  # Reduced padding around the label

city_entry = tk.Entry(input_frame, font=label_font)
city_entry.grid(row=0, column=1, padx=10, pady=10)  # Reduced padding for the entry box

get_weather_button = tk.Button(input_frame, text="Know Weather", command=get_weather, font=label_font, bg="#00796b",
                               fg="white")
get_weather_button.grid(row=1, columnspan=2, pady=15)  # Reduced padding below the button

result_frame = tk.Frame(root, bg="#e0f7fa", bd=0)  # Set background to match overall theme
result_frame.pack(pady=15)  # Reduced padding for the result frame

result_label = tk.Label(result_frame, text="", font=("Helvetica", 16), bg="#e0f7fa", fg="black")  # Set to background color
result_label.pack(pady=10)  # Reduced padding around the result label

loading_label = tk.Label(result_frame, text="Loading...", font=label_font, bg="#e0f7fa")
loading_label.pack_forget()

root.protocol("WM_DELETE_WINDOW", on_closing)

root.after(1000, lambda: speak("Welcome Sir, I am your Weather Notifier Nancy 2.0"))
root.after(2000, lambda: speak("Sir, please Enter the name of the city that you want to know the temperature:"))

root.mainloop()
