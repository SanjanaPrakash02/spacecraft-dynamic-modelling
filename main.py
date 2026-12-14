"""Frontend-only graphical block editor prototype.

Run with: python3 main.py
Requires Python 3 with Tkinter. No third-party packages are used.
"""

import tkinter as tk
from tkinter import simpledialog, messagebox


class SumBlock:
    """A visual Sum block with N inputs and one output."""

    WIDTH = 150
    HEADER_HEIGHT = 30
    PORT_GAP = 25
    PORT_RADIUS = 5

    def __init__(self, canvas, x, y, input_count=2):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.input_count = input_count
        self.items = []
        self.draw()

    @property
    def height(self):
        return max(86, self.HEADER_HEIGHT + 22 + (self.input_count - 1) * self.PORT_GAP + 24)

    def draw(self):
        for item in self.items:
            self.canvas.delete(item)
        self.items.clear()

        x1, y1 = self.x, self.y
        x2, y2 = x1 + self.WIDTH, y1 + self.height

        self.items.append(self.canvas.create_rectangle(
            x1, y1, x2, y2, fill="#f4f7fb", outline="#34495e", width=2
        ))
        self.items.append(self.canvas.create_rectangle(
            x1, y1, x2, y1 + self.HEADER_HEIGHT,
            fill="#dce8f5", outline="#34495e", width=1
        ))
        self.items.append(self.canvas.create_text(
            (x1 + x2) / 2, y1 + self.HEADER_HEIGHT / 2,
            text="SUM", font=("TkDefaultFont", 10, "bold"), fill="#20354a"
        ))
        self.items.append(self.canvas.create_text(
            (x1 + x2) / 2, y1 + self.HEADER_HEIGHT + 12,
            text="+", font=("TkDefaultFont", 18, "bold"), fill="#20354a"
        ))

        first_port_y = y1 + self.HEADER_HEIGHT + 22
        for index in range(self.input_count):
            port_y = first_port_y + index * self.PORT_GAP
            self.items.append(self.canvas.create_oval(
                x1 - self.PORT_RADIUS, port_y - self.PORT_RADIUS,
                x1 + self.PORT_RADIUS, port_y + self.PORT_RADIUS,
                fill="white", outline="#245b87", width=2
            ))
            self.items.append(self.canvas.create_text(
                x1 + 14, port_y, text=f"in{index + 1}",
                anchor="w", font=("TkDefaultFont", 8), fill="#34495e"
            ))

        output_y = (first_port_y + first_port_y + (self.input_count - 1) * self.PORT_GAP) / 2
        self.items.append(self.canvas.create_oval(
            x2 - self.PORT_RADIUS, output_y - self.PORT_RADIUS,
            x2 + self.PORT_RADIUS, output_y + self.PORT_RADIUS,
            fill="white", outline="#21834a", width=2
        ))
        self.items.append(self.canvas.create_text(
            x2 - 14, output_y, text="out",
            anchor="e", font=("TkDefaultFont", 8), fill="#34495e"
        ))

        # Tag all visual items so the complete block can be selected and moved.
        for item in self.items:
            self.canvas.addtag_withtag(self.tag, item)

    @property
    def tag(self):
        return f"sum_block_{id(self)}"

    def contains(self, x, y):
        return self.x <= x <= self.x + self.WIDTH and self.y <= y <= self.y + self.height

    def move_to(self, x, y):
        self.x = x
        self.y = y
        self.draw()

    def configure(self, parent):
        new_count = simpledialog.askinteger(
            "Configure Sum Block",
            "Number of input ports (2–20):",
            parent=parent,
            minvalue=2,
            maxvalue=20,
            initialvalue=self.input_count,
        )
        if new_count is not None:
            self.input_count = new_count
            self.draw()


class BlockEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Spacecraft Dynamic Modelling — Block Editor")
        self.root.geometry("1000x650")
        self.blocks = []
        self.active_block = None
        self.drag_offset = (0, 0)

        self._build_layout()
        self.canvas.bind("<Button-1>", self.on_canvas_press)
        self.canvas.bind("<B1-Motion>", self.on_canvas_drag)
        self.canvas.bind("<Double-Button-1>", self.on_canvas_double_click)
        self.canvas.bind("<ButtonRelease-1>", self.on_canvas_release)

    def _build_layout(self):
        outer = tk.Frame(self.root)
        outer.pack(fill="both", expand=True)

        library = tk.Frame(outer, width=190, bg="#edf1f5", padx=10, pady=10)
        library.pack(side="left", fill="y")
        library.pack_propagate(False)

        tk.Label(
            library, text="Block Library", bg="#edf1f5",
            font=("TkDefaultFont", 12, "bold")
        ).pack(anchor="w", pady=(0, 12))

        tk.Label(
            library, text="Drag this block into the workspace:",
            bg="#edf1f5", wraplength=165, justify="left"
        ).pack(anchor="w", pady=(0, 8))

        sum_button = tk.Button(library, text="＋  Sum", relief="raised", cursor="hand2")
        sum_button.pack(fill="x", pady=4)
        sum_button.bind("<ButtonPress-1>", self.on_library_press)
        sum_button.bind("<B1-Motion>", self.on_library_drag)
        sum_button.bind("<ButtonRelease-1>", self.on_library_release)

        tk.Label(
            library,
            text="Tip: double-click a block to configure it.",
            bg="#edf1f5", fg="#526273", wraplength=165, justify="left"
        ).pack(anchor="w", pady=(18, 0))

        workspace_frame = tk.Frame(outer, padx=8, pady=8)
        workspace_frame.pack(side="right", fill="both", expand=True)

        tk.Label(
            workspace_frame, text="Workspace",
            font=("TkDefaultFont", 12, "bold")
        ).pack(anchor="w", pady=(0, 6))

        self.canvas = tk.Canvas(
            workspace_frame, bg="white", highlightthickness=1,
            highlightbackground="#c7d0d9"
        )
        self.canvas.pack(fill="both", expand=True)

        self.canvas.create_text(
            18, 18, anchor="nw",
            text="Drop blocks here",
            fill="#a0aab4", font=("TkDefaultFont", 10, "italic"),
            tags=("workspace_hint",)
        )

        self.status = tk.StringVar(value="Ready")
        tk.Label(
            self.root, textvariable=self.status, anchor="w",
            relief="sunken", padx=8
        ).pack(side="bottom", fill="x")

    def on_library_press(self, event):
        self.status.set("Dragging a Sum block…")

    def on_library_drag(self, event):
        pass

    def on_library_release(self, event):
        canvas_x = self.canvas.winfo_rootx()
        canvas_y = self.canvas.winfo_rooty()
        x_root = event.x_root
        y_root = event.y_root

        if (canvas_x <= x_root <= canvas_x + self.canvas.winfo_width()
                and canvas_y <= y_root <= canvas_y + self.canvas.winfo_height()):
            x = self.canvas.canvasx(x_root - canvas_x)
            y = self.canvas.canvasy(y_root - canvas_y)
            self.canvas.delete("workspace_hint")
            block = SumBlock(self.canvas, max(30, x - 75), max(35, y - 35))
            self.blocks.append(block)
            self.status.set("Sum block added. Double-click it to configure.")
        else:
            self.status.set("Ready")

    def on_canvas_press(self, event):
        x = self.canvas.canvasx(event.x)
        y = self.canvas.canvasy(event.y)
        self.active_block = None

        for block in reversed(self.blocks):
            if block.contains(x, y):
                self.active_block = block
                self.drag_offset = (x - block.x, y - block.y)
                break

    def on_canvas_drag(self, event):
        if self.active_block is not None:
            x = self.canvas.canvasx(event.x) - self.drag_offset[0]
            y = self.canvas.canvasy(event.y) - self.drag_offset[1]
            self.active_block.move_to(max(10, x), max(10, y))

    def on_canvas_double_click(self, event):
        x = self.canvas.canvasx(event.x)
        y = self.canvas.canvasy(event.y)
        for block in reversed(self.blocks):
            if block.contains(x, y):
                block.configure(self.root)
                self.status.set(f"Sum block configured with {block.input_count} inputs.")
                return

    def on_canvas_release(self, event):
        self.active_block = None


def main():
    root = tk.Tk()
    BlockEditor(root)
    root.mainloop()


if __name__ == "__main__":
    main()
