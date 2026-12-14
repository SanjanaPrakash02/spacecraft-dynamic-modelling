# Spacecraft Dynamic Modelling — GUI Frontend

A Python/Tkinter frontend prototype for a graphical block environment used to model, simulate, and analyse spacecraft dynamics.

## Current prototype

- A block library on the left with a **Sum** block.
- Drag a Sum block into the workspace.
- Double-click a Sum block to choose its number of input ports (2–20).
- The block displays the configured number of inputs on the left and exactly one output on the right.

This is a frontend-only prototype. It does not implement spacecraft equations, a simulation engine, or a C++ backend. Those can be connected later through a clearly defined interface.

## Requirements

- Python 3
- Tkinter (often packaged separately on Linux as `python3-tk`)

No third-party Python packages are required.

## Run

```bash
python3 main.py
```

To check Tkinter availability:

```bash
python3 -m tkinter
```

On Debian/Ubuntu, if Tkinter is missing and package installation is available:

```bash
sudo apt install python3-tk
```

## Basic use

1. Run `python3 main.py`.
2. Drag **Sum** from the Block Library into the workspace.
3. Double-click the block to change the number of input ports.
4. Drag the block by its body to reposition it.

## Project boundary

Keep the GUI and block configuration separate from the future simulation/backend layer. Do not put proprietary backend source, internal datasets, credentials, or restricted project documents in this public repository. Confirm applicable institutional rules before adding any project-specific material.
