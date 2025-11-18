import tkinter as tk
from datetime import datetime


class ClockApp:
    def __init__(self, root: tk.Tk) -> None:
        root.title("Milliseconds Clock")
        root.resizable(False, False)

        self._label = tk.Label(
            root,
            font=("Courier", 32, "bold"),
            bg="black",
            fg="#00FF41",
            width=20,
            padx=20,
            pady=20,
        )
        self._label.pack()

        self.update_clock()

    def update_clock(self) -> None:
        now = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        self._label.config(text=now)
        self._label.after(10, self.update_clock)


def main() -> None:
    root = tk.Tk()
    ClockApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
