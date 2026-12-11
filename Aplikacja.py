import tkinter as tk

from Projekt import (
    SinglyLinkedList,
    DoublyLinkedList,
    CircularSinglyLinkedList,
    CircularDoublyLinkedList,
    Queue,
    Stack,
)

# interfejs graficzny GUI został stworzony z pomoca AI
class DataStructuresApp:
    def __init__(self, app_window):
        self.window = app_window
        self.window.title("Struktury danych")
        self.window.geometry("820x460")

        self.structures = {
            "lista jednokierunkowa": SinglyLinkedList(),
            "lista dwukierunkowa": DoublyLinkedList(),
            "lista cykliczna jednokierunkowa": CircularSinglyLinkedList(),
            "lista cykliczna dwukierunkowa": CircularDoublyLinkedList(),
            "kolejka FIFO": Queue(),
            "stos LIFO": Stack(),
        }

        self.highlighted_value = None

        top_frame = tk.Frame(self.window)
        top_frame.pack(pady=8)

        tk.Label(top_frame, text="Struktura:").pack(side="left", padx=5)
        self.selected_name = tk.StringVar(value="lista jednokierunkowa")
        tk.OptionMenu(
            top_frame,
            self.selected_name,
            *self.structures.keys(),
            command=self.on_structure_change,
        ).pack(side="left", padx=5)


        tk.Label(top_frame, text="Liczba całkowita:").pack(side="left", padx=(15, 5))
        self.entry = tk.Entry(top_frame, width=15)
        self.entry.pack(side="left", padx=5)


        self.buttons_frame = tk.Frame(self.window)
        self.buttons_frame.pack(pady=6)

        info_frame = tk.Frame(self.window)
        info_frame.pack(pady=6)

        self.stats_label = tk.Label(
            info_frame,
            text="Początek: brak | Koniec: brak | Liczba elementów: 0",
            font=("Arial", 10, "bold"),
        )
        self.stats_label.pack()

        self.result_label = tk.Label(
            info_frame,
            text="Wynik ostatniej operacji: -",
            font=("Arial", 10),
        )
        self.result_label.pack(pady=(3, 0))

        canvas_frame = tk.Frame(self.window)
        canvas_frame.pack(fill="both", expand=True, padx=12, pady=8)

        self.canvas = tk.Canvas(canvas_frame, bg="white", bd=1, relief="solid")
        h_scroll = tk.Scrollbar(canvas_frame, orient="horizontal", command=self.canvas.xview)
        self.canvas.configure(xscrollcommand=h_scroll.set)

        self.canvas.pack(fill="both", expand=True)
        h_scroll.pack(fill="x")

        self.on_structure_change("lista jednokierunkowa")

    def get_int_input(self):
        raw = self.entry.get().strip()
        try:
            value = int(raw)
        except ValueError:
            self.set_result(
                f"Błąd: '{raw}' nie jest liczbą całkowitą!" if raw else "Błąd: wpisz liczbę całkowitą!",
                is_error=True,
            )
            return None
        self.entry.delete(0, tk.END)
        return value

    def set_result(self, text, is_error=False):
        self.result_label.config(
            text=f"Wynik ostatniej operacji: {text}",
            fg="red" if is_error else "black",
        )

    def on_structure_change(self, name):
        self.highlighted_value = None
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()

        struct = self.structures[name]

        if name == "kolejka FIFO":
            buttons = [
                ("Enqueue", lambda: self.execute_op(struct.enqueue, "enqueue", needs_int=True)),
                ("Dequeue", lambda: self.execute_op(struct.dequeue, "dequeue")),
                ("Peek", lambda: self.execute_op(struct.peek, "peek")),
            ]
        elif name == "stos LIFO":
            buttons = [
                ("Push", lambda: self.execute_op(struct.push, "push", needs_int=True)),
                ("Pop", lambda: self.execute_op(struct.pop, "pop")),
            ]
        else:
            buttons = [
                ("Dodaj na początek", lambda: self.execute_op(struct.add_at_beginning, "add_at_beginning", needs_int=True)),
                ("Dodaj na koniec", lambda: self.execute_op(struct.add_at_end, "add_at_end", needs_int=True)),
                ("Usuń z początku", lambda: self.execute_op(struct.remove_from_beginning, "remove_from_beginning")),
                ("Usuń z końca", lambda: self.execute_op(struct.remove_from_end, "remove_from_end")),
                ("Usuń wartość", lambda: self.execute_op(struct.remove_value, "remove_value", needs_int=True)),
                ("Szukaj", lambda: self.execute_find(struct)),
            ]

        for label, cmd in buttons:
            tk.Button(self.buttons_frame, text=label, command=cmd).pack(side="left", padx=4)

        self.set_result(f"wybrano strukturę '{name}'")
        self.refresh_ui()

    def execute_op(self, func, op_name, needs_int=False):
        self.highlighted_value = None
        if needs_int:
            val = self.get_int_input()
            if val is None:
                return
            res = func(val)
            self.set_result(f"{op_name}({val}) -> {res}")
        else:
            res = func()
            self.set_result(f"{op_name}() -> {res}")
        self.refresh_ui()

    def execute_find(self, struct):
        val = self.get_int_input()
        if val is None:
            return
        node = struct.find(val)
        if node is not None:
            self.highlighted_value = node.value
            self.set_result(f"find({val}) -> znaleziono węzeł z wartością {node.value}")
        else:
            self.highlighted_value = None
            self.set_result(f"find({val}) -> None (nie znaleziono)")
        self.refresh_ui()

    def refresh_ui(self):
        name = self.selected_name.get()
        struct = self.structures[name]
        items = struct.to_list()


        if name in ("kolejka FIFO", "stos LIFO"):
            count = struct.size()
            head_node = struct._list.head
            tail_node = struct._list.tail
        else:
            count = struct.count_elements()
            head_node = struct.head
            tail_node = struct.tail

        start_val = head_node.value if head_node is not None else "brak"
        end_val = tail_node.value if tail_node is not None else "brak"

        self.stats_label.config(
            text=f"Początek: {start_val}  |  Koniec: {end_val}  |  Liczba elementów: {count}"
        )

        self.draw_structure(name, items)

    def draw_structure(self, name, items):
        self.canvas.delete("all")

        if not items:
            self.canvas.configure(scrollregion=(0, 0, 780, 240))
            self.canvas.create_text(390, 120, text="Struktura jest pusta", fill="gray", font=("Arial", 11))
            return

        is_doubly = name in ("lista dwukierunkowa", "lista cykliczna dwukierunkowa")
        is_circular = name in ("lista cykliczna jednokierunkowa", "lista cykliczna dwukierunkowa")

        node_w = 70
        node_h = 40
        gap = 45
        start_x = 45
        y1 = 90
        y2 = y1 + node_h
        y_mid = (y1 + y2) / 2

        total_w = start_x + len(items) * (node_w + gap) + 40
        self.canvas.configure(scrollregion=(0, 0, max(total_w, 780), 240))

        centers = []

        for i, val in enumerate(items):
            x1 = start_x + i * (node_w + gap)
            x2 = x1 + node_w
            cx = (x1 + x2) / 2
            centers.append((x1, x2, cx))

            fill_color = "#fff3cd" if self.highlighted_value == val else "#e8f0fe"
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=fill_color, outline="black", width=1.5)
            self.canvas.create_text(cx, y_mid, text=str(val), font=("Arial", 11, "bold"))

            # Podpisy początku i końca nad węzłami
            if i == 0:
                self.canvas.create_text(cx, y1 - 14, text="POCZĄTEK", font=("Arial", 8, "bold"), fill="green")
            if i == len(items) - 1:
                offset = -28 if len(items) == 1 else -14
                self.canvas.create_text(cx, y1 + offset, text="KONIEC", font=("Arial", 8, "bold"), fill="blue")

            # Strzałki pomiędzy sąsiednimi węzłami
            if i < len(items) - 1:
                next_x1 = x2 + gap
                if is_doubly:
                    self.canvas.create_line(x2, y_mid - 7, next_x1, y_mid - 7, arrow=tk.LAST, width=1.5)
                    self.canvas.create_line(next_x1, y_mid + 7, x2, y_mid + 7, arrow=tk.LAST, width=1.5)
                else:
                    self.canvas.create_line(x2, y_mid, next_x1, y_mid, arrow=tk.LAST, width=1.5)

        first_x1, first_x2, first_cx = centers[0]
        last_x1, last_x2, last_cx = centers[-1]

        if not is_circular:
            self.canvas.create_line(last_x2, y_mid, last_x2 + 25, y_mid, arrow=tk.LAST, width=1.5)
            self.canvas.create_text(last_x2 + 45, y_mid, text="None", font=("Arial", 9))
        else:
            # 1. Dolna zielona strzałka: KONIEC -> POCZĄTEK (tail.next_node)
            loop_y = y2 + 35
            if len(items) == 1:
                self.canvas.create_line(
                    last_cx + 12, y2,
                    last_cx + 12, loop_y,
                    first_cx - 12, loop_y,
                    first_cx - 12, y2,
                    arrow=tk.LAST, fill="green", width=1.5
                )
            else:
                self.canvas.create_line(
                    last_cx, y2,
                    last_cx, loop_y,
                    first_cx, loop_y,
                    first_cx, y2,
                    arrow=tk.LAST, fill="green", width=1.5
                )
            self.canvas.create_text(
                (first_cx + last_cx) / 2,
                loop_y + 13,
                text="powrót do początku (next)",
                font=("Arial", 8),
                fill="green",
            )

            # 2. Górna niebieska strzałka: POCZĄTEK -> KONIEC (head.previous_node)
            if is_doubly:
                top_y = y1 - 45
                self.canvas.create_line(
                    first_x1, y_mid - 7,
                              first_x1 - 18, y_mid - 7,
                              first_x1 - 18, top_y,
                              last_x2 + 18, top_y,
                              last_x2 + 18, y_mid - 7,
                    last_x2, y_mid - 7,
                    arrow=tk.LAST, fill="blue", width=1.5
                )
                self.canvas.create_text(
                    (first_cx + last_cx) / 2,
                    top_y - 12,
                    text="przejście do końca (previous)",
                    font=("Arial", 8),
                    fill="blue",
                )


if __name__ == "__main__":
    app_window = tk.Tk()
    DataStructuresApp(app_window)
    app_window.mainloop()