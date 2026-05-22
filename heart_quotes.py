import sys
import math
import random
import argparse
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout,
    QGraphicsDropShadowEffect
)
from PySide6.QtCore import (
    Qt, QTimer, QPropertyAnimation, QEasingCurve,
    QRect, QPoint
)
from PySide6.QtGui import QFont, QScreen, QColor

LOVE_QUOTES = [
    "愿得一心人，白头不相离。",
    "山有木兮木有枝，心悦君兮君不知。",
    "玲珑骰子安红豆，入骨相思知不知。",
    "两情若是久长时，又岂在朝朝暮暮。",
    "执子之手，与子偕老。",
    "一日不见，如三秋兮。",
    "身无彩凤双飞翼，心有灵犀一点通。",
    "曾经沧海难为水，除却巫山不是云。",
    "衣带渐宽终不悔，为伊消得人憔悴。",
    "此情可待成追忆，只是当时已惘然。",
    "天涯地角有穷时，只有相思无尽处。",
    "死生契阔，与子成说。",
    "问世间，情是何物，直教生死相许。",
    "在天愿作比翼鸟，在地愿为连理枝。",
    "情不知所起，一往而深。",
    "人生若只如初见，何事秋风悲画扇。",
    "花开堪折直须折，莫待无花空折枝。",
    "众里寻他千百度，蓦然回首，那人却在灯火阑珊处。",
    "柔情似水，佳期如梦。",
    "你是我生命中最美的遇见。",
    "与你相遇，好幸运。",
    "我想和你一起慢慢变老。",
    "你是我写过最美的情书。",
    "遇见你之前，我没想过结婚；遇见你之后，我没想过别人。",
    "春风十里，不及你微微一笑。",
    "时光静好，与君语；细水流年，与君同。",
    "一生一世一双人，半醉半醒半浮生。",
    "愿有岁月可回首，且以深情共白头。",
    "你若安好，便是晴天。",
    "你是我温暖的手套，冰冷的啤酒，带着阳光味道的衬衫，日复一日的梦想。",
    "海底月是天上月，眼前人是心上人。",
    "从前车马很慢，书信很远，一生只够爱一个人。",
    "你是年少的欢喜，这句话反过来也是你。",
    "我遇见你，然后我就知道我要和你在一起了。",
    "我喜欢的样子你都有。",
    "想你的时候，夕阳也温柔。",
    "山河远阔，人间烟火，无一是你，无一不是你。",
    "Love is not about how many days you have been together.",
    "I love you not because of who you are, but because of who I am with you.",
    "In all the world, there is no heart for me like yours.",
    "I fell in love with the way you touched me without using your hands.",
    "Love is composed of a single soul inhabiting two bodies.",
    "You know you're in love when reality is better than your dreams.",
    "I love you more than I have ever found a way to say to you.",
    "Every time I see you, I fall in love all over again.",
    "The best thing to hold onto in life is each other.",
    "Love recognizes no barriers.",
    "I will love you until the stars go out.",
    "You are my today and all of my tomorrows.",
    "Together is a beautiful place to be.",
    "Where there is love there is life.",
    "Love is the whole thing. We are only pieces.",
    "My heart is and always will be yours.",
    "To the world you may be one person, but to one person you may be the world.",
    "Whatever our souls are made of, his and mine are the same.",
    "I have found the one whom my soul loves.",
    "You make my heart smile.",
    "In your light I learn how to love.",
    "My heart beats for you.",
    "Every love story is beautiful, but ours is my favorite.",
    "I choose you. And I'll choose you over and over.",
    "I am who I am because of you.",
    "You are my sun, my moon, and all my stars.",
    "If I know what love is, it is because of you.",
    "Love is patient, love is kind.",
    "You are the last thought in my mind before I drift off to sleep.",
    "I have died every day waiting for you.",
    "You are the finest, loveliest, tenderest person I have ever known.",
    "I would find you in any lifetime.",
    "You are my heart, my life, my one and only thought.",
    "Every moment with you is a moment I treasure.",
    "I look at you and see the rest of my life in front of my eyes.",
    "You are the poem I never knew how to write.",
    "I carry your heart with me, I carry it in my heart.",
    "We loved with a love that was more than love.",
    "You are my paradise and I would happily get stranded on you.",
    "You are the source of my joy, the center of my world.",
    "My soul and your soul are forever tangled.",
    "I love you with every beat of my heart.",
    "You are the answer to every prayer I've offered.",
    "In you, I've found the love of my life and my closest friend.",
    "You make every day feel like a dream come true.",
    "I never want to stop making memories with you.",
    "You are the reason I believe in love.",
    "My heart is full because of you.",
    "With you, every moment is magical.",
    "You are my favorite notification.",
    "I love you to the moon and back.",
    "You had me at hello.",
    "You are my once-in-a-lifetime love.",
    "I love you more than pizza. And that's saying a lot.",
    "You are the butter to my bread, the breath to my life.",
    "Every love song is about you.",
    "You are the best thing that's ever been mine.",
    "I love you beyond measure.",
    "You are my heart's delight.",
    "I love you with all the breath in my body.",
    "You are my favorite place to go when my mind searches for peace.",
    "I love you more than yesterday, less than tomorrow.",
    "You complete me.",
    "You are my greatest adventure.",
    "I love you not only for what you are, but for what I am when I am with you.",
]

HEART_WINDOW_COUNT = 100

COLOR_PALETTES = [
    {"bg": "#FFE4E1", "fg": "#8B0000", "accent": "#FF6B6B"},
    {"bg": "#FFF0F5", "fg": "#C71585", "accent": "#FF69B4"},
    {"bg": "#FFF5EE", "fg": "#CD5C5C", "accent": "#FF7F50"},
    {"bg": "#F0F8FF", "fg": "#4169E1", "accent": "#87CEEB"},
    {"bg": "#F5FFFA", "fg": "#2E8B57", "accent": "#98FB98"},
    {"bg": "#FFFFF0", "fg": "#DAA520", "accent": "#FFD700"},
    {"bg": "#FAF0E6", "fg": "#8B4513", "accent": "#DEB887"},
    {"bg": "#F8F8FF", "fg": "#483D8B", "accent": "#6A5ACD"},
    {"bg": "#FFF5F5", "fg": "#B22222", "accent": "#FF4500"},
    {"bg": "#F0FFF0", "fg": "#006400", "accent": "#32CD32"},
]


def heart_curve(t, scale=1.0):
    x = 16 * math.sin(t) ** 3
    y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
    return x * scale, -y * scale


def generate_heart_positions(count, screen_width, screen_height, window_size):
    positions = []
    scale = min(screen_width, screen_height) * 0.018
    center_x = screen_width / 2
    center_y = screen_height / 2 - window_size[1] / 2

    for i in range(count):
        t = 2 * math.pi * i / count
        hx, hy = heart_curve(t, scale)
        x = center_x + hx - window_size[0] / 2
        y = center_y + hy - window_size[1] / 2
        positions.append((x, y))

    return positions


def generate_fill_positions(count, screen_width, screen_height, window_size):
    positions = []
    margin = 10
    w, h = window_size

    cols = max(1, int((screen_width - margin * 2) / (w + 5)))
    rows = max(1, int((screen_height - margin * 2) / (h + 5)))
    total_slots = cols * rows

    step_x = (screen_width - margin * 2) / max(1, cols)
    step_y = (screen_height - margin * 2) / max(1, rows)

    indices = list(range(total_slots))
    random.shuffle(indices)

    for i in range(count):
        idx = indices[i % total_slots]
        col = idx % cols
        row = idx // cols
        x = margin + col * step_x + (step_x - w) / 2
        y = margin + row * step_y + (step_y - h) / 2
        positions.append((x, y))

    return positions


class QuoteWindow(QWidget):
    def __init__(self, quote, palette, window_id, total_windows, config):
        super().__init__()
        self.window_id = window_id
        self.config = config

        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)

        w, h = config["width"], config["height"]
        self.resize(w, h)

        container = QWidget(self)
        container.setGeometry(0, 0, w, h)

        radius = config.get("border_radius", 12)
        opacity = config.get("bg_opacity", 0.92)
        opacity_int = int(opacity * 255)

        bg_color = palette["bg"]
        r, g, b = self._hex_to_rgb(bg_color)
        bg_rgba = f"rgba({r}, {g}, {b}, {opacity_int})"

        container.setStyleSheet(f"""
            QWidget {{
                background-color: {bg_rgba};
                border: 2px solid {palette['accent']};
                border-radius: {radius}px;
            }}
        """)

        self.shadow = QGraphicsDropShadowEffect()
        self.shadow.setBlurRadius(15)
        self.shadow.setXOffset(0)
        self.shadow.setYOffset(3)
        self.shadow.setColor(QColor(0, 0, 0, 80))
        container.setGraphicsEffect(self.shadow)

        main_layout = QVBoxLayout(container)
        main_layout.setContentsMargins(15, 10, 15, 10)
        main_layout.setSpacing(8)

        font_size = config.get("font_size", 12)
        quote_label = QLabel(quote)
        quote_font = QFont("Arial", font_size)
        quote_font.setBold(True)
        quote_label.setFont(quote_font)
        quote_label.setStyleSheet(f"color: {palette['fg']}; background: transparent;")
        quote_label.setAlignment(Qt.AlignCenter)
        quote_label.setWordWrap(True)
        main_layout.addWidget(quote_label, stretch=1)

        self.setWindowOpacity(0)

        self.target_x = 0
        self.target_y = 0
        self._anims = []

    @staticmethod
    def _hex_to_rgb(hex_color):
        hex_color = hex_color.lstrip("#")
        return tuple(int(hex_color[i:i + 2], 16) for i in (0, 2, 4))

    def animate_move(self, target_x, target_y, duration=800, easing=QEasingCurve.OutCubic):
        start_x = self.x()
        start_y = self.y()

        start_pos = QPoint(int(start_x), int(start_y))
        end_pos = QPoint(int(target_x), int(target_y))
        anim = QPropertyAnimation(self, b"pos")
        anim.setDuration(duration)
        anim.setStartValue(start_pos)
        anim.setEndValue(end_pos)
        anim.setEasingCurve(easing)
        anim.start()
        self._anims.append(anim)

    def fade_in(self, duration=600):
        anim = QPropertyAnimation(self, b"windowOpacity")
        anim.setDuration(duration)
        anim.setStartValue(0)
        anim.setEndValue(1)
        anim.setEasingCurve(QEasingCurve.OutCubic)
        anim.start()
        self._anims.append(anim)
        return anim

    def close_with_animation(self, duration=400):
        self.anim_fade = QPropertyAnimation(self, b"windowOpacity")
        self.anim_fade.setDuration(duration)
        self.anim_fade.setStartValue(1)
        self.anim_fade.setEndValue(0)
        self.anim_fade.setEasingCurve(QEasingCurve.InCubic)
        self.anim_fade.start()

        start_rect = self.geometry()
        end_rect = QRect(
            start_rect.center().x(),
            start_rect.center().y(),
            0, 0
        )

        self.anim_geom = QPropertyAnimation(self, b"geometry")
        self.anim_geom.setDuration(duration)
        self.anim_geom.setStartValue(start_rect)
        self.anim_geom.setEndValue(end_rect)
        self.anim_geom.setEasingCurve(QEasingCurve.InBack)
        self.anim_geom.start()

        self.anim_geom.finished.connect(self.close)

    def mousePressEvent(self, event):
        self.close_with_animation()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.close_with_animation()
        super().keyPressEvent(event)


class HeartQuoteApp:
    def __init__(self, config):
        self.config = config
        self.count = min(config["count"], len(LOVE_QUOTES))
        self.windows = []
        self.screen_width = 0
        self.screen_height = 0

    def run(self):
        app = QApplication(sys.argv)
        app.setStyle("Fusion")

        screen = QApplication.primaryScreen()
        geometry = screen.geometry()
        self.screen_width = geometry.width()
        self.screen_height = geometry.height()

        print(f"Starting Heart Quote System with {self.count} windows...")
        print(f"Screen: {self.screen_width}x{self.screen_height}")

        window_size = (self.config["width"], self.config["height"])

        heart_positions = generate_heart_positions(
            self.count, self.screen_width, self.screen_height, window_size
        )
        fill_positions = generate_fill_positions(
            self.count, self.screen_width, self.screen_height, window_size
        )

        selected_quotes = random.sample(LOVE_QUOTES, self.count)
        shuffled_palettes = random.sample(COLOR_PALETTES * 10, self.count)[:self.count]

        for i in range(self.count):
            quote = selected_quotes[i]
            palette = shuffled_palettes[i]
            window = QuoteWindow(
                quote=quote,
                palette=palette,
                window_id=i + 1,
                total_windows=self.count,
                config=self.config,
            )

            window.target_x, window.target_y = fill_positions[i]
            start_x, start_y = heart_positions[i]
            window.move(int(start_x), int(start_y))

            self.windows.append(window)

        QTimer.singleShot(100, self._start_animation_sequence)

        sys.exit(app.exec())

    def _start_animation_sequence(self):
        for w in self.windows:
            w.show()

        for i, w in enumerate(self.windows):
            delay = i * 20

            def do_fade(win):
                win.fade_in(duration=600)

            QTimer.singleShot(delay, lambda win=w: do_fade(win))

        scatter_delay = self.config.get("scatter_delay", 2500)
        QTimer.singleShot(scatter_delay, self._scatter_animation)

    def _scatter_animation(self):
        print("Scattering windows to fill screen...")
        move_duration = self.config.get("move_duration", 2000)
        for i, w in enumerate(self.windows):
            delay = i * 40

            def do_move(win, dur=move_duration):
                win.animate_move(
                    int(win.target_x), int(win.target_y),
                    duration=dur,
                    easing=QEasingCurve.OutCubic
                )

            QTimer.singleShot(delay, lambda win=w: do_move(win))

        if self.config.get("auto_close", False):
            close_delay = 5000
            QTimer.singleShot(close_delay, self._auto_close)

    def _auto_close(self):
        print("Auto-closing windows...")
        for i, w in enumerate(self.windows):
            delay = i * 60
            QTimer.singleShot(delay, lambda win=w: win.close_with_animation(duration=400))


def parse_args():
    parser = argparse.ArgumentParser(description="Heart-shaped Full-screen Quote Display")
    parser.add_argument("count", nargs="?", type=int, default=HEART_WINDOW_COUNT,
                        help="Number of quote windows (default: 100)")
    parser.add_argument("--width", type=int, default=280,
                        help="Window width (default: 280)")
    parser.add_argument("--height", type=int, default=120,
                        help="Window height (default: 120)")
    parser.add_argument("--font-size", type=int, default=12,
                        help="Font size (default: 12)")
    parser.add_argument("--border-radius", type=int, default=12,
                        help="Border radius (default: 12)")
    parser.add_argument("--bg-opacity", type=float, default=0.92,
                        help="Background opacity 0-1 (default: 0.92)")
    parser.add_argument("--scatter-delay", type=int, default=2500,
                        help="Delay before scatter animation in ms (default: 2500)")
    parser.add_argument("--move-duration", type=int, default=2000,
                        help="Duration of scatter move animation in ms (default: 2000)")
    parser.add_argument("--auto-close", action="store_true",
                        help="Auto close after display")
    return parser.parse_args()


def main():
    args = parse_args()

    config = {
        "count": max(6, min(args.count, len(LOVE_QUOTES))),
        "width": args.width,
        "height": args.height,
        "font_size": args.font_size,
        "border_radius": args.border_radius,
        "bg_opacity": max(0.5, min(args.bg_opacity, 1.0)),
        "scatter_delay": args.scatter_delay,
        "move_duration": args.move_duration,
        "auto_close": args.auto_close,
    }

    app = HeartQuoteApp(config=config)
    app.run()


if __name__ == "__main__":
    main()
