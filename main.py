import sys
import random
import math
import argparse
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget,
    QHBoxLayout, QFrame
)
from PySide6.QtCore import Qt, QTimer, QSize, QPropertyAnimation, QEasingCurve
from PySide6.QtGui import QFont, QScreen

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
    "Love is not about how many days, months, or years you have been together. Love is about how much you love each other every single day.",
    "I love you not because of who you are, but because of who I am when I am with you.",
    "In all the world, there is no heart for me like yours. In all the world, there is no love for you like mine.",
    "I fell in love with the way you touched me without using your hands.",
    "Love is composed of a single soul inhabiting two bodies.",
    "You know you're in love when you can't fall asleep because reality is finally better than your dreams.",
    "I love you more than I have ever found a way to say to you.",
    "Every time I see you, I fall in love all over again.",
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
    "The best thing to hold onto in life is each other.",
    "Love recognizes no barriers.",
]

COLOR_PALETTES = [
    {"bg": "#FFE4E1", "fg": "#8B0000", "accent": "#FF6B6B", "border": "#FFB6C1"},
    {"bg": "#FFF0F5", "fg": "#C71585", "accent": "#FF69B4", "border": "#FFB6C1"},
    {"bg": "#FFF5EE", "fg": "#CD5C5C", "accent": "#FF7F50", "border": "#FFA07A"},
    {"bg": "#F0F8FF", "fg": "#4169E1", "accent": "#87CEEB", "border": "#ADD8E6"},
    {"bg": "#F5FFFA", "fg": "#2E8B57", "accent": "#98FB98", "border": "#90EE90"},
    {"bg": "#FFFFF0", "fg": "#DAA520", "accent": "#FFD700", "border": "#F0E68C"},
    {"bg": "#FAF0E6", "fg": "#8B4513", "accent": "#DEB887", "border": "#D2B48C"},
    {"bg": "#F8F8FF", "fg": "#483D8B", "accent": "#6A5ACD", "border": "#9370DB"},
]


WINDOW_STYLES = {
    "normal": Qt.Window,
    "frameless": Qt.FramelessWindowHint,
    "splash": Qt.SplashScreen | Qt.WindowStaysOnTopHint,
}


class LoveQuoteWindow(QMainWindow):
    def __init__(self, quote, palette, window_id, total_windows, config):
        super().__init__()
        self.window_id = window_id
        self.config = config
        
        self.setWindowTitle(f"Love Quote {window_id}/{total_windows}")
        
        screen = QApplication.primaryScreen()
        screen_geometry = screen.geometry()
        self.screen_width = screen_geometry.width()
        self.screen_height = screen_geometry.height()
        
        self.setWindowFlags(config.get("window_flag", Qt.WindowStaysOnTopHint))
        
        if config.get("frameless"):
            self.setWindowFlags(self.windowFlags() | Qt.FramelessWindowHint)
        
        self.resize(config["width"], config["height"])
        
        self._setup_ui(quote, palette)
    
    def _setup_ui(self, quote, palette):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(25, 20, 25, 20)
        main_layout.setSpacing(12)
        
        central_widget.setStyleSheet(f"""
            QWidget {{
                background-color: {palette['bg']};
                border-radius: {self.config.get('border_radius', 8)}px;
            }}
        """)
        
        font_size = self.config.get("font_size", 13)
        quote_label = QLabel(quote)
        quote_font = QFont("Arial", font_size)
        quote_font.setBold(True)
        quote_label.setFont(quote_font)
        quote_label.setStyleSheet(f"""
            color: {palette['fg']};
            background-color: transparent;
        """)
        quote_label.setAlignment(Qt.AlignCenter)
        quote_label.setWordWrap(True)
        main_layout.addWidget(quote_label, stretch=1)
        
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        line.setStyleSheet(f"""
            background-color: {palette['accent']};
            color: {palette['accent']};
            min-height: 2px;
            max-height: 2px;
        """)
        main_layout.addWidget(line)
        
        hint_label = QLabel("Click to close")
        hint_font = QFont("Arial", 9)
        hint_label.setFont(hint_font)
        hint_label.setStyleSheet(f"""
            color: {palette['accent']};
            background-color: transparent;
        """)
        hint_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(hint_label)
    
    def mousePressEvent(self, event):
        self.close()
    
    def set_position(self, x, y):
        self.move(int(x), int(y))


class LoveQuoteApp:
    def __init__(self, config):
        self.config = config
        self.window_count = min(config["count"], len(LOVE_QUOTES))
        self.windows = []
    
    def _get_positions_random(self):
        positions = []
        w = self.config["width"]
        h = self.config["height"]
        for _ in range(self.window_count):
            x = random.randint(50, max(50, self.screen_width - w - 50))
            y = random.randint(50, max(50, self.screen_height - h - 50))
            positions.append((x, y))
        return positions
    
    def _get_positions_grid(self):
        positions = []
        w = self.config["width"]
        h = self.config["height"]
        margin = 50
        available_w = self.screen_width - margin * 2
        available_h = self.screen_height - margin * 2
        
        cols = math.ceil(math.sqrt(self.window_count))
        rows = math.ceil(self.window_count / cols)
        
        step_x = available_w / cols
        step_y = available_h / rows
        
        for i in range(self.window_count):
            col = i % cols
            row = i // cols
            x = margin + col * step_x + (step_x - w) / 2
            y = margin + row * step_y + (step_y - h) / 2
            positions.append((x, y))
        return positions
    
    def _get_positions_cascade(self):
        positions = []
        w = self.config["width"]
        h = self.config["height"]
        center_x = (self.screen_width - w) / 2
        center_y = (self.screen_height - h) / 2
        offset = 30
        
        for i in range(self.window_count):
            x = center_x - (self.window_count // 2 - i) * offset
            y = center_y + i * offset
            positions.append((x, y))
        return positions
    
    def _get_positions_circle(self):
        positions = []
        w = self.config["width"]
        h = self.config["height"]
        center_x = self.screen_width / 2
        center_y = self.screen_height / 2
        radius = min(self.screen_width, self.screen_height) * 0.3
        
        for i in range(self.window_count):
            angle = 2 * math.pi * i / self.window_count - math.pi / 2
            x = center_x + radius * math.cos(angle) - w / 2
            y = center_y + radius * math.sin(angle) - h / 2
            positions.append((x, y))
        return positions
    
    def run(self):
        app = QApplication(sys.argv)
        app.setStyle("Fusion")
        
        screen = QApplication.primaryScreen()
        self.screen_width = screen.geometry().width()
        self.screen_height = screen.geometry().height()
        
        layout = self.config.get("layout", "random")
        position_funcs = {
            "random": self._get_positions_random,
            "grid": self._get_positions_grid,
            "cascade": self._get_positions_cascade,
            "circle": self._get_positions_circle,
        }
        positions = position_funcs.get(layout, self._get_positions_random)()
        
        print(f"Starting Love Quote Application with {self.window_count} windows...")
        print(f"Layout: {layout} | Style: {'frameless' if self.config.get('frameless') else 'normal'}")
        print("Click any window or press Escape to close it.")
        
        selected_quotes = random.sample(LOVE_QUOTES, self.window_count)
        
        timer = QTimer()
        window_index = [0]
        
        def create_next_window():
            if window_index[0] >= self.window_count:
                timer.stop()
                return
            
            idx = window_index[0]
            quote = selected_quotes[idx]
            palette = random.choice(COLOR_PALETTES)
            window = LoveQuoteWindow(
                quote=quote,
                palette=palette,
                window_id=idx + 1,
                total_windows=self.window_count,
                config=self.config,
            )
            x, y = positions[idx]
            window.set_position(x, y)
            window.show()
            
            if self.config.get("animate"):
                window.setWindowOpacity(0)
                anim = QPropertyAnimation(window, b"windowOpacity")
                anim.setDuration(500)
                anim.setStartValue(0)
                anim.setEndValue(1)
                anim.setEasingCurve(QEasingCurve.OutCubic)
                anim.start()
                window._anim = anim
            
            self.windows.append(window)
            window_index[0] += 1
        
        timer.timeout.connect(create_next_window)
        timer.start(self.config.get("delay", 300))
        
        if self.config.get("autoclose"):
            def check_autoclose():
                if not self.windows:
                    return
                self.windows = [w for w in self.windows if w.isVisible()]
                if not self.windows:
                    print("All windows closed. Goodbye!")
                    app.quit()
            
            check_timer = QTimer()
            check_timer.timeout.connect(check_autoclose)
            check_timer.start(500)
        else:
            def check_windows():
                if not self.windows:
                    return
                self.windows = [w for w in self.windows if w.isVisible()]
                if not self.windows:
                    print("All windows closed. Goodbye!")
                    app.quit()
            
            check_timer = QTimer()
            check_timer.timeout.connect(check_windows)
            check_timer.start(500)
        
        sys.exit(app.exec())


def parse_args():
    parser = argparse.ArgumentParser(description="Love Quote Display Application")
    parser.add_argument("count", nargs="?", type=int, default=5,
                        help="Number of windows to display (default: 5)")
    parser.add_argument("--layout", choices=["random", "grid", "cascade", "circle"],
                        default="random", help="Window layout style (default: random)")
    parser.add_argument("--style", choices=["normal", "frameless"],
                        default="normal", help="Window border style (default: normal)")
    parser.add_argument("--width", type=int, default=450,
                        help="Window width (default: 450)")
    parser.add_argument("--height", type=int, default=220,
                        help="Window height (default: 220)")
    parser.add_argument("--font-size", type=int, default=13,
                        help="Font size for quotes (default: 13)")
    parser.add_argument("--border-radius", type=int, default=8,
                        help="Window border radius (default: 8)")
    parser.add_argument("--delay", type=int, default=300,
                        help="Delay between windows in ms (default: 300)")
    parser.add_argument("--animate", action="store_true",
                        help="Enable fade-in animation")
    parser.add_argument("--always-on-top", action="store_true",
                        help="Keep windows always on top")
    return parser.parse_args()


def main():
    args = parse_args()
    
    config = {
        "count": max(1, min(args.count, len(LOVE_QUOTES))),
        "layout": args.layout,
        "width": args.width,
        "height": args.height,
        "font_size": args.font_size,
        "border_radius": args.border_radius,
        "delay": args.delay,
        "animate": args.animate,
        "frameless": args.style == "frameless",
        "always_on_top": args.always_on_top,
        "window_flag": Qt.WindowStaysOnTopHint if args.always_on_top else Qt.Window,
        "autoclose": False,
    }
    
    app = LoveQuoteApp(config=config)
    app.run()


if __name__ == "__main__":
    main()
