# Virtual Mouse & Keyboard — Full Setup Guide (VS Code)

This project uses your webcam and hand gestures to:
- Move your mouse cursor with your index finger
- Click by pinching index + middle finger together
- Type on an on-screen keyboard by hovering + pinching over a key

Follow these steps exactly, in order. Total time: about 30–45 minutes.

---

## STEP 1 — Install Python

1. Go to https://www.python.org/downloads/
2. Download the latest **Python 3.11 or 3.12** (avoid the very newest version — MediaPipe sometimes lags behind).
3. Run the installer.
   - **Windows:** IMPORTANT — check the box "Add Python to PATH" before clicking Install.
   - **Mac:** just run the .pkg installer normally.
4. Check it worked. Open a terminal (Command Prompt / Terminal app) and type:
   ```
   python --version
   ```
   You should see something like `Python 3.11.9`. (On Mac you might need `python3 --version`.)

---

## STEP 2 — Install VS Code

1. Go to https://code.visualstudio.com/ and download/install it.
2. Open VS Code.
3. Go to the Extensions icon on the left sidebar (looks like 4 squares).
4. Search **"Python"** (by Microsoft) and click Install.

---

## STEP 3 — Create the project folder

1. On your Desktop (or anywhere you like), create a new folder named:
   ```
   VirtualMouseKeyboard
   ```
2. Open VS Code.
3. Go to **File → Open Folder** and select that folder.

---

## STEP 4 — Add the project files

Inside your `VirtualMouseKeyboard` folder, create these files (File → New File in VS Code) and paste in the matching code. All the code is provided in the files I've already created for you alongside this guide — just copy each one into a same-named file in VS Code:

```
VirtualMouseKeyboard/
│
├── HandTrackingModule.py     <- hand-detection engine (used by both programs below)
├── VirtualMouse.py           <- run this to control your mouse with your hand
├── VirtualKeyboard.py        <- run this to type using hand gestures
├── requirements.txt          <- list of packages to install
└── README.md                 <- this guide
```

If you downloaded the ready-made files from me, just drag all 5 files into that VS Code folder — no copy-pasting needed.

---

## STEP 5 — Create a virtual environment (keeps packages tidy)

In VS Code, open a terminal: **Terminal → New Terminal**.

Make sure you're inside the project folder, then run:

**Windows:**
```
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```
python3 -m venv venv
source venv/bin/activate
```

You'll know it worked because you'll see `(venv)` at the start of your terminal line.

> If VS Code pops up a message asking "Select Python Interpreter", choose the one that says `('venv': venv)`.

---

## STEP 6 — Install the required packages

With the virtual environment active (you see `(venv)`), run:

```
pip install -r requirements.txt
```

This installs:
- **opencv-python** — reads your webcam and draws on the video
- **mediapipe** — Google's hand-tracking AI model
- **numpy** — math helper
- **pyautogui** — actually moves/clicks your real mouse
- **pynput** — actually sends real keyboard key presses

Wait for it to finish (1–3 minutes depending on internet speed).

---

## STEP 7 — Give camera permission (Mac only)

If you're on a Mac: the first time you run the script, macOS will ask for camera permission for VS Code / Terminal. Click **Allow**. If you miss it, go to:
**System Settings → Privacy & Security → Camera** and enable it for VS Code / Terminal.

---

## STEP 8 — Run the Virtual Mouse

In the VS Code terminal (with `(venv)` still active), run:

```
python VirtualMouse.py
```

A window will open showing your webcam feed.

**How to use it:**
- Hold up **only your index finger** → your real mouse cursor moves.
- Hold up **index + middle finger together, then pinch them close** → this performs a **click**.
- Press **`q`** on your keyboard (with the camera window selected) to quit.

Tip: Keep your hand inside the pink rectangle shown on screen — that's the "active zone" that maps to your full screen.

---

## STEP 9 — Run the Virtual Keyboard

Stop the mouse script first (press `q`), then run:

```
python VirtualKeyboard.py
```

**How to use it:**
- Move your index finger over a letter key — it highlights.
- Bring your middle finger close to your index finger (pinch) while hovering — it "presses" that key and actually types it (try opening Notepad/TextEdit first and clicking into it, so you can see the real key presses appear there).
- Press **`q`** to quit.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'cv2'` | Your venv isn't active, or install didn't finish. Re-run Step 5 then Step 6. |
| Webcam window is black / doesn't open | Close any other app using the webcam (Zoom, Teams, etc.) and try again. |
| Mouse moves too jumpy | Increase `smoothening` value at the top of `VirtualMouse.py` (try 7 or 8). |
| Cursor doesn't reach screen edges | Adjust `frameR` (try lowering it to 60) in `VirtualMouse.py`. |
| `mediapipe` fails to install | Make sure your Python version is 3.9–3.12, not 3.13+. Reinstall Python if needed. |
| Clicks not registering | Bring your fingers closer together (lower the `40` threshold in the `length < 40` line if needed). |

---

## Optional next steps (once it's working)

- Add a "right-click" gesture (e.g., ring finger up).
- Add scrolling (two fingers moving up/down).
- Combine both scripts into one program with a toggle key to switch between mouse mode and keyboard mode.

That's the full project — good luck, and have fun building it!
