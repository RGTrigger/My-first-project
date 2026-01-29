# 🌦️ Weather Notifier – Nancy 2.0

A professional desktop-based **Weather Notifier application** built using **Python and Tkinter**, capable of fetching real-time weather information for any city and delivering the results both visually and through **voice feedback**.

---

## 📌 Overview

**Weather Notifier – Nancy 2.0** is an interactive GUI application that allows users to:

* Enter a city name
* Fetch current temperature and weather conditions
* Hear the weather update via text-to-speech
* Experience a clean, user-friendly graphical interface

The application uses a reliable weather API and integrates speech synthesis to enhance accessibility and user experience.

---

## ✨ Key Features

* 🌍 **Real-time Weather Data**
  Fetches current temperature and weather conditions for a given city.

* 🖥️ **Graphical User Interface (GUI)**
  Built with Tkinter and enhanced using images and custom styling.

* 🔊 **Voice Assistance (Text-to-Speech)**
  Speaks weather updates using Microsoft SAPI (Windows).

* ⚠️ **Robust Error Handling**
  Gracefully handles invalid city names, API errors, and network issues.

* 🎨 **Custom UI Assets**
  Includes background images, icons, and interface logos.

---

## 🛠️ Technologies Used

* **Python 3**
* **Tkinter** – GUI framework
* **Requests** – API communication
* **Pillow (PIL)** – Image handling
* **Visual Crossing Weather API**
* **VBScript (SAPI.SpVoice)** – Text-to-speech (Windows)

---

## 📂 Project Structure

```
WeatherApp/
│
├── WeatherApp.py          # Main application file
├── speak.vbs              # Text-to-speech script
├── background.png         # Background image
├── interface_logo.png     # Interface logo
├── title_icon.png         # Application icon
├── logo.png / logo1.png   # Additional UI assets
├── README.md              # Project documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/WeatherApp.git
cd WeatherApp
```

### 2️⃣ Install Required Libraries

```bash
pip install requests pillow
```

> **Note:**
> This project is designed for **Windows OS** due to its use of `SAPI.SpVoice`.

---

## ▶️ How to Run

```bash
python WeatherApp.py
```

1. Enter a city name
2. Click **“Know Weather”**
3. View and hear the weather update

---

## 🚨 Important Notes

* Ensure an **active internet connection**
* API key is embedded for educational purposes
* Voice output uses the default Windows voice engine

---

## 🎯 Use Cases

* Beginner-friendly Python GUI project
* Desktop weather assistant
* Demonstration of API integration and TTS
* Academic and learning-based project

---

## 👤 Author

**Gaurav**
B.Tech Student | AI & Python Developer
Learning-focused project to explore GUI development, APIs, and voice integration.

---

## 📜 License

This project is released under the **MIT License**.
You are free to use, modify, and distribute it for learning and personal use.

---

⭐ If you found this project helpful, consider starring the repository!
