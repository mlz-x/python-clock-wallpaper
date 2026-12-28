
import tkinter as tk
import tkinter.font as tkfont

from math import sin, cos, pi
from PIL import Image, ImageDraw, ImageFilter, ImageTk

from src.clock import get_current_time


class WallpaperRenderer:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Wallpaper")
        self.root.state("zoomed")
        self.root.configure(bg="#1B1B23")

        self.canvas = tk.Canvas(
            root,
            bg="#1B1B23",
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        self.font = tkfont.Font(
            family="Consolas",
            size=17
        )

        self.scale = 1

        self.glow_photo = None
        self.glow_cache_key = None
        self.update_job = None

        self.root.bind("<Configure>", self.on_resize)

        self.update_display()

    def on_resize(self, event):
        if event.widget == self.root:
            if self.update_job:
                self.root.after_cancel(self.update_job)

            self.update_job = self.root.after(
                100,
                self.update_display
            )

    def draw_coloured_line(self, x, y, segments):
        current_x = x

        for text, colour in segments:
            self.canvas.create_text(
                current_x,
                y,
                text=text,
                anchor="nw",
                font=self.font,
                fill=colour
            )

            current_x += self.font.measure(text)

    def draw_code(self, data, x, y):
        line_height = 37 * self.scale

        purple = "#B48EDE"
        lavender = "#C6A0F6"
        teal = "#77BDBB"
        orange = "#E69A72"
        green = "#91B77D"
        punctuation = "#89B4D4"
        bracket = "#8296D8"

        day = f'{data["day"]:02d}'
        month = f'{data["month"]:02d}'
        year = f'{data["year"]:04d}'
        hour = f'{data["hour"]:02d}'
        minute = f'{data["minute"]:02d}'
        second = f'{data["second"]:02d}'

        lines = [
            [
                ("const ", purple),
                ("currentTime ", lavender),
                ("= ", punctuation),
                ("{", bracket)
            ],
            [
                ("    day", teal),
                (": ", punctuation),
                (day, orange),
                (",", punctuation)
            ],
            [
                ("    month", teal),
                (": ", punctuation),
                (month, orange),
                (",", punctuation)
            ],
            [
                ("    year", teal),
                (": ", punctuation),
                (year, orange),
                (",", punctuation)
            ],
            [
                ("    dayOfWeek", teal),
                (": ", punctuation),
                ('"', punctuation),
                (data["day_of_week"], green),
                ('"', punctuation),
                (",", punctuation)
            ],
            [
                ("    hour", teal),
                (": ", punctuation),
                (hour, orange),
                (",", punctuation)
            ],
            [
                ("    minute", teal),
                (": ", punctuation),
                (minute, orange),
                (",", punctuation)
            ],
            [
                ("    second", teal),
                (": ", punctuation),
                (second, orange),
                (",", punctuation)
            ],
            [
                ("    dayProgress", teal),
                (": ", punctuation),
                (f'{data["day_progress"]:.2f}', orange),
                ("%", punctuation)
            ],
            [
                ("}", bracket),
                (";", punctuation)
            ]
        ]

        for index, segments in enumerate(lines):
            self.draw_coloured_line(
                x,
                y + index * line_height,
                segments
            )

    def create_clock_glow(self, radius):
        spread = round(35 * self.scale)
        size = 2 * (round(radius) + spread)

        cache_key = (size, spread, self.scale)

        if self.glow_cache_key == cache_key:
            return

        mask = Image.new(
            "L",
            (size, size),
            0
        )

        draw = ImageDraw.Draw(mask)

        draw.ellipse(
            (
                spread,
                spread,
                size - spread,
                size - spread
            ),
            outline=85,
            width=max(1, round(9 * self.scale))
        )

        mask = mask.filter(
            ImageFilter.GaussianBlur(
                round(10 * self.scale)
            )
        )

        glow = Image.new(
            "RGBA",
            (size, size),
            (170, 75, 235, 0)
        )

        glow.putalpha(mask)

        self.glow_photo = ImageTk.PhotoImage(glow)
        self.glow_cache_key = cache_key

    def draw_analogue_clock(self, x, y, radius, data):
        self.create_clock_glow(radius)

        self.canvas.create_image(
            x,
            y,
            image=self.glow_photo,
            anchor="center"
        )

        self.canvas.create_oval(
            x - radius,
            y - radius,
            x + radius,
            y + radius,
            outline="#6E2892",
            width=max(1, round(2 * self.scale))
        )

        seconds = data["second"]
        minutes = data["minute"] + seconds / 60
        hours = (data["hour"] % 12) + minutes / 60

        angles = [
            (hours / 12) * 2 * pi,
            (minutes / 60) * 2 * pi,
            (seconds / 60) * 2 * pi
        ]

        lengths = [
            radius * 0.48,
            radius * 0.70,
            radius * 0.78
        ]

        colours = [
            "#C9C9D8",
            "#C9C9D8",
            "#D49B7C"
        ]

        widths = [
            max(1, round(5 * self.scale)),
            max(1, round(3 * self.scale)),
            max(1, round(2 * self.scale))
        ]

        for angle, length, colour, width in zip(
            angles, lengths, colours, widths
        ):
            end_x = x + sin(angle) * length
            end_y = y - cos(angle) * length

            self.canvas.create_line(
                x,
                y,
                end_x,
                end_y,
                fill=colour,
                width=width
            )

        ticker_radius = 4 * self.scale

        self.canvas.create_oval(
            x - ticker_radius,
            y - ticker_radius,
            x + ticker_radius,
            y + ticker_radius,
            fill="#D9D9E5",
            outline=""
        )

    def update_display(self):
        self.update_job = None
        self.canvas.delete("all")

        data = get_current_time()

        width = self.root.winfo_width()
        height = self.root.winfo_height()

        self.scale = min(
            width / 1280,
            height / 800
        )

        self.font.configure(
            size=max(1, round(17 * self.scale))
        )

        layout_width = 530 * self.scale
        layout_height = 370 * self.scale

        left = (width - layout_width) / 2
        top = (height - layout_height) / 2

        self.draw_code(
            data,
            left,
            top
        )

        self.draw_analogue_clock(
            left + 460 * self.scale,
            top + 175 * self.scale,
            72 * self.scale,
            data
        )

        self.update_job = self.root.after(
            1000,
            self.update_display
        )