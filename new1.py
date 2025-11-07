import tkinter as tk
from tkinter import scrolledtext

# Node class
class InstrumentNode:
    def __init__(self, name):
        self.name = name
        self.next = None

# Linked list class
class InstrumentList:
    def __init__(self):
        self.head = None

    def add_instrument(self, name):
        new_node = InstrumentNode(name)
        if not self.head:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    def remove_instrument(self, name):
        if not self.head:
            return False
        if self.head.name == name:
            self.head = self.head.next
            return True
        temp = self.head
        while temp.next and temp.next.name != name:
            temp = temp.next
        if not temp.next:
            return False
        temp.next = temp.next.next
        return True

    def play_instrument(self, name):
        temp = self.head
        while temp:
            if temp.name == name:
                return f"🎵 Playing {name} 🎶"
            temp = temp.next
        return f"{name} not found."

    def get_nodes(self):
        nodes = []
        temp = self.head
        while temp:
            nodes.append(temp.name)
            temp = temp.next
        return nodes

# GUI class
class MusicalAppGUI:
    def __init__(self, root):
        self.list = InstrumentList()
        root.title("🎶 Musical Instrument App")
        root.geometry("700x500")

        # Top input
        top_frame = tk.Frame(root)
        top_frame.pack(pady=10)

        tk.Label(top_frame, text="Instrument Name:").pack(side=tk.LEFT)
        self.input_field = tk.Entry(top_frame, width=30)
        self.input_field.pack(side=tk.LEFT)

        # Display area
        self.display_area = scrolledtext.ScrolledText(root, width=80, height=5, font=("Monospace", 12))
        self.display_area.pack(pady=10)

        # Canvas for linked list
        self.canvas = tk.Canvas(root, width=680, height=200, bg="white")
        self.canvas.pack(pady=10)

        # Buttons
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Add", width=10, command=self.add_instrument).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Remove", width=10, command=self.remove_instrument).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Display", width=10, command=self.display_instruments).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Play", width=10, command=self.play_instrument).pack(side=tk.LEFT, padx=5)

    def add_instrument(self):
        name = self.input_field.get().strip()
        if name:
            self.list.add_instrument(name)
            self.display_area.delete(1.0, tk.END)
            self.display_area.insert(tk.END, f"{name} added to the list.")
            self.input_field.delete(0, tk.END)
            self.draw_linked_list()

    def remove_instrument(self):
        name = self.input_field.get().strip()
        if name:
            removed = self.list.remove_instrument(name)
            self.display_area.delete(1.0, tk.END)
            self.display_area.insert(tk.END, f"{name} removed from the list." if removed else f"{name} not found.")
            self.input_field.delete(0, tk.END)
            self.draw_linked_list()

    def display_instruments(self):
        nodes = self.list.get_nodes()
        if not nodes:
            self.display_area.delete(1.0, tk.END)
            self.display_area.insert(tk.END, "No instruments in the list.")
        else:
            self.display_area.delete(1.0, tk.END)
            self.display_area.insert(tk.END, "🎼 Instruments:\n" + "\n".join(f"• {n}" for n in nodes))
        self.draw_linked_list()

    def play_instrument(self):
        name = self.input_field.get().strip()
        if name:
            result = self.list.play_instrument(name)
            self.display_area.delete(1.0, tk.END)
            self.display_area.insert(tk.END, result)
            self.input_field.delete(0, tk.END)

    def draw_linked_list(self):
        self.canvas.delete("all")
        nodes = self.list.get_nodes()
        x, y = 20, 80
        box_width = 100
        box_height = 40
        spacing = 120

        for i, name in enumerate(nodes):
            # Draw node box
            self.canvas.create_rectangle(x, y, x + box_width, y + box_height, fill="#cce5ff", outline="black")
            self.canvas.create_text(x + box_width / 2, y + box_height / 2, text=name, font=("Arial", 12, "bold"))

            # Draw arrow to next node
            if i < len(nodes) - 1:
                self.canvas.create_line(x + box_width, y + box_height / 2,
                                        x + spacing, y + box_height / 2,
                                        arrow=tk.LAST, width=2)
            x += spacing

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = MusicalAppGUI(root)
    root.mainloop()
