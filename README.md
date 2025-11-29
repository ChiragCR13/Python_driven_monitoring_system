# 🛡️ Real-Time System Monitoring and Telemetry Suite

This project is a sophisticated multi-component Python suite designed to monitor user events, manage system processes, and securely transfer diagnostic data. It demonstrates advanced competencies in **system control logic, event-driven programming, and network protocol implementation**, which are highly transferable skills for embedded and industrial control systems.

## ⚙️ System Architecture

The suite is built from four interdependent Python modules that manage the data flow pipeline and system lifecycle:

1.  [cite_start]**User Input Acquisition Module (`keystrokemodified.py`):** Captures high-fidelity user input for diagnostic logging[cite: 7].
2.  [cite_start]**Event Handler / Data Filter (`triggeridea.py`):** Monitors active application windows and conditionally activates data logging based on targeted criteria[cite: 15, 17].
3.  [cite_start]**Process Supervisor (`starter.py`):** Manages the entire process lifecycle (starting and terminating scripts) and initiates the data transfer process[cite: 19].
4.  [cite_start]**Remote Telemetry Module (`sender.py`):** Securely transfers captured log data to a remote control/analysis server[cite: 4, 18].

---

## ✨ Technical Highlights & Features

### 1. Advanced Data Acquisition (Input Module)

* [cite_start]**High-Fidelity Input:** Records keystrokes with precision, handling **case sensitivity** and **special characters** by utilizing Windows API for `CapsLock` state and a lookup dictionary for `Shift` characters[cite: 9].
* [cite_start]**Data Integrity Protocol:** Implements a systematic logging mechanism that rotates data, saving current input to `keystroke.txt` while preserving prior session data in a backup file (`keystroke_backup.txt`)[cite: 7].

### 2. Event-Driven System Control (Starter & Trigger)

* [cite_start]**Process Supervisor Logic:** The `starter.py` script continuously checks the active window title and uses `subprocess` to **launch or terminate** the Event Handler based on whether a browser (Chrome, Firefox, etc.) is open[cite: 15, 19].
* [cite_start]**Conditional Triggering:** The Event Handler uses OS automation (`pygetwindow`, `pyautogui`, `pyperclip`) to read the active URL and only triggers the input acquisition script when a specific target domain is visited, ensuring **focused data capture**[cite: 15, 17].
* [cite_start]**Timed Resource Management:** The input acquisition script is automatically terminated after a set duration (20 seconds in `triggeridea.py` / 40 seconds in the initial design) to minimize resource consumption and keep the logs systematic[cite: 12].

### 3. Secure Telemetry (Sender Module)

* [cite_start]**Secure Connection Protocol:** Built using the **Paramiko** library to establish a secure SSH connection to a remote host[cite: 18].
* [cite_start]**Reliable File Transfer:** Leverages **SCP (Secure Copy Protocol)** to securely transfer logs (`keystroke.txt`, `networkdatabase.txt`, etc.) to the designated server[cite: 18].

---

## 🛠️ Technology Stack

| Component | Key Python Libraries Used | Description |
| :--- | :--- | :--- |
| **Input Acquisition** | `pynput`, `ctypes` | Capturing low-level keyboard events. |
| **System Control** | `subprocess`, `pygetwindow` | Managing processes and monitoring window states. |
| **Automation** | `pyautogui`, `pyperclip` | OS-level interaction (e.g., copying browser URLs). |
| **Secure Comms** | `paramiko`, `scp` | Establishing secure remote connections and file transfer. |

## 🚀 How to Run the Project

1.  **Clone the Repository:** Download all Python files (`starter.py`, `sender.py`, etc.).
2.  **Install Dependencies:** Install the required external libraries:
    ```bash
    pip install pynput pygetwindow pyautogui pyperclip paramiko scp
    ```
3.  **Configure:** **Modify variables** in `sender.py` (e.g., `REMOTE_HOST`, `USERNAME`) and `triggeridea.py` (e.g., `TARGET_URL`) to match your testing environment.
4.  **Execute Supervisor:** Run the main supervisor script from your terminal:
    ```bash
    python starter.py
    ```