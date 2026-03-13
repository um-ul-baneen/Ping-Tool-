# 🌐 Ping Tool

A Python-based network ping utility with a graphical interface, real-time latency graphing, and automatic result logging.

---

## ✨ Features

- **Ping Functionality** — Send ping requests to any hostname or IP address
- **Graphical Interface** — Clean and easy-to-use GUI built with Tkinter (`ping_gui.py`)
- **Live Latency Graph** — Visualizes response times in real time, exportable as `ping_plot.png`
- **Result Logging** — Automatically saves ping output to `ping_results.txt`
- **CSV Export** — Stores ping data in `ping_data.csv` for further analysis

---

## 📁 Project Structure

```
Ping-Tool/
│
├── ping_tool.py.py       # Core ping logic
├── ping_gui.py           # GUI interface (Tkinter)
├── ping_data.csv         # Auto-generated ping data (CSV)
├── ping_results.txt      # Auto-generated ping results log
├── ping_plot.png         # Auto-generated latency graph image
└── README.md
```

---

## 🚀 Installation

### Prerequisites

- Python 3.x

### Steps

1. **Clone the repository**

```bash
git clone https://github.com/um-ul-baneen/Ping-Tool-.git
cd Ping-Tool-
```

2. **Install dependencies**

```bash
pip install matplotlib
```

3. **Run the application**

```bash
python ping_gui.py
```

---

## 📖 Usage

1. Launch the app by running `ping_gui.py`
2. Enter a **hostname or IP address** (e.g. `google.com` or `8.8.8.8`)
3. Click **Start Ping** to begin sending packets
4. View the **live latency graph** updating in real time
5. Click **Stop** to end — results are saved to `ping_results.txt` and `ping_data.csv`

---

## ⚠️ Notes

- On **Windows**, the tool uses the built-in `ping` command via subprocess
- On **Linux/macOS**, you may need `sudo` permissions for ICMP packets
- The graph is automatically saved as `ping_plot.png` after each session

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 🙋‍♂️ Author

**Baneen**  
AI Student | Python Developer  
[GitHub](https://github.com/um-ul-baneen)
