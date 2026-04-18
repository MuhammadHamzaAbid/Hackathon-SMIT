
import sys, random, time, json, os
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QLabel, QPushButton, QFrame, QStackedWidget,
    QRadioButton, QButtonGroup, QSlider, QLineEdit, QTableWidget,
    QTableWidgetItem, QHeaderView, QScrollArea, QMessageBox, QSizePolicy,
    QSpacerItem, QProgressBar, QSpinBox
)
from PyQt5.QtCore import Qt, QTimer, QSize
from PyQt5.QtGui import QFont, QColor, QPalette, QIcon

import matplotlib
matplotlib.use("Qt5Agg")
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure

# ── QUESTION BANK ──
QUESTIONS = [
    {"q":"Which keyword defines a function in Python?","opts":{"A":"func","B":"define","C":"def","D":"function"},"ans":"C","cat":"Python Basics","diff":1},
    {"q":"Output of print(type(10))?","opts":{"A":"<class 'float'>","B":"<class 'int'>","C":"<class 'str'>","D":"<class 'num'>"},"ans":"B","cat":"Python Basics","diff":1},
    {"q":"Which is a mutable data type?","opts":{"A":"tuple","B":"str","C":"list","D":"int"},"ans":"C","cat":"Python Basics","diff":1},
    {"q":"What does len() return?","opts":{"A":"Data type","B":"Memory size","C":"Number of elements","D":"Last index"},"ans":"C","cat":"Python Basics","diff":1},
    {"q":"Floor division operator?","opts":{"A":"/","B":"//","C":"%","D":"**"},"ans":"B","cat":"Python Basics","diff":1},
    {"q":"Key-value pair data structure?","opts":{"A":"List","B":"Tuple","C":"Set","D":"Dictionary"},"ans":"D","cat":"Data Structures","diff":1},
    {"q":"List index access time complexity?","opts":{"A":"O(n)","B":"O(1)","C":"O(log n)","D":"O(n²)"},"ans":"B","cat":"Data Structures","diff":2},
    {"q":"Method to add element at list end?","opts":{"A":"add()","B":"insert()","C":"append()","D":"extend()"},"ans":"C","cat":"Data Structures","diff":1},
    {"q":"What does a set NOT allow?","opts":{"A":"Integers","B":"Strings","C":"Duplicates","D":"Booleans"},"ans":"C","cat":"Data Structures","diff":2},
    {"q":"Dict O(1) average operation?","opts":{"A":"Sort","B":"Lookup by key","C":"Find max","D":"Iterate all"},"ans":"B","cat":"Data Structures","diff":2},
    {"q":"Best loop for known iterations?","opts":{"A":"while","B":"do-while","C":"for","D":"repeat"},"ans":"C","cat":"Control Flow","diff":1},
    {"q":"What does 'break' do in a loop?","opts":{"A":"Skip iteration","B":"Exit loop","C":"Restart","D":"Pause"},"ans":"B","cat":"Control Flow","diff":1},
    {"q":"Output: for i in range(3): print(i)?","opts":{"A":"1 2 3","B":"0 1 2","C":"0 1 2 3","D":"1 2"},"ans":"B","cat":"Control Flow","diff":2},
    {"q":"Keyword to skip current iteration?","opts":{"A":"pass","B":"skip","C":"continue","D":"next"},"ans":"C","cat":"Control Flow","diff":2},
    {"q":"x after: x=0; while x<5: x+=1?","opts":{"A":"3","B":"4","C":"5","D":"6"},"ans":"C","cat":"Control Flow","diff":3},
    {"q":"Function calling itself is?","opts":{"A":"Nested","B":"Lambda","C":"Recursive","D":"Generator"},"ans":"C","cat":"Functions","diff":2},
    {"q":"Return value without return stmt?","opts":{"A":"0","B":"False","C":"None","D":"empty str"},"ans":"C","cat":"Functions","diff":2},
    {"q":"Valid lambda expression?","opts":{"A":"lambda: x+y","B":"lambda x,y: x+y","C":"def lambda(x)","D":"lambda(x)=x"},"ans":"B","cat":"Functions","diff":3},
    {"q":"Variable scope inside function?","opts":{"A":"Global","B":"Local","C":"Universal","D":"Module"},"ans":"B","cat":"Functions","diff":2},
    {"q":"What does *args allow?","opts":{"A":"Keyword args","B":"Default args","C":"Variable positional","D":"No args"},"ans":"C","cat":"Functions","diff":3},
    {"q":"OOP principle for inheritance?","opts":{"A":"Encapsulation","B":"Polymorphism","C":"Inheritance","D":"Abstraction"},"ans":"C","cat":"OOP","diff":2},
    {"q":"First param of class method?","opts":{"A":"this","B":"cls","C":"self","D":"me"},"ans":"C","cat":"OOP","diff":1},
    {"q":"Method called on object creation?","opts":{"A":"__start__","B":"__init__","C":"__new__","D":"__create__"},"ans":"B","cat":"OOP","diff":2},
    {"q":"Method overriding means?","opts":{"A":"Same name in one class","B":"Redefine parent in child","C":"Call many times","D":"Hide method"},"ans":"B","cat":"OOP","diff":3},
    {"q":"Static method decorator?","opts":{"A":"@classmethod","B":"@staticmethod","C":"@property","D":"@static"},"ans":"B","cat":"OOP","diff":3},
]
MARKS={1:1,2:2,3:3}; PENALTY={1:0.25,2:0.5,3:1.0}; DIFF_LABELS={1:"Easy",2:"Medium",3:"Hard"}

# ── STYLES ──
SIDEBAR_CSS = """
QFrame#sidebar {background:#1a1d2e; border-right:1px solid #2a2f45;}
"""
NAV_BTN = """
QPushButton {background:transparent; color:#8a8ea8; border:none; text-align:left;
             padding:12px 18px; font-size:13px; border-radius:8px; margin:2px 8px;}
QPushButton:hover {background:#262b42; color:#f0f0f5;}
QPushButton:checked {background:#6c5ce7; color:#ffffff; font-weight:bold;}
"""
CARD_CSS = """
QFrame.card {background:#1e2235; border:1px solid #2a2f45; border-radius:12px; padding:16px;}
"""
BTN_PRIMARY = """
QPushButton {background:#6c5ce7; color:white; border:none; border-radius:8px;
             padding:12px 24px; font-size:13px; font-weight:bold;}
QPushButton:hover {background:#7d6ff0;}
QPushButton:pressed {background:#5a4bd6;}
"""
BTN_SECONDARY = """
QPushButton {background:#262b42; color:#ccc; border:1px solid #2a2f45; border-radius:8px;
             padding:12px 24px; font-size:13px;}
QPushButton:hover {background:#303658; color:white;}
"""
INPUT_CSS = """
QLineEdit {background:#12141e; color:#f0f0f5; border:1px solid #2a2f45; border-radius:8px;
           padding:10px 14px; font-size:14px;}
QLineEdit:focus {border:1px solid #6c5ce7;}
"""
TABLE_CSS = """
QTableWidget {background:#1e2235; color:#f0f0f5; border:none; gridline-color:#2a2f45; font-size:12px;}
QTableWidget::item {padding:6px;}
QHeaderView::section {background:#262b42; color:#8a8ea8; border:none; padding:8px; font-weight:bold;}
QTableWidget::item:selected {background:#6c5ce7;}
"""
SCROLL_CSS = """
QScrollArea {border:none; background:#0f1117;}
QScrollBar:vertical {background:#1a1d2e; width:8px; border-radius:4px;}
QScrollBar::handle:vertical {background:#3a3f5a; border-radius:4px; min-height:30px;}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {height:0;}
"""
RADIO_CSS = """
QRadioButton {color:#c0c0d0; font-size:12px; spacing:8px; padding:4px 0;}
QRadioButton::indicator {width:16px; height:16px;}
QRadioButton::indicator:checked {background:#6c5ce7; border:2px solid #6c5ce7; border-radius:8px;}
QRadioButton::indicator:unchecked {background:#1a1d2e; border:2px solid #3a3f5a; border-radius:8px;}
"""
SLIDER_CSS = """
QSlider::groove:horizontal {background:#1a1d2e; height:6px; border-radius:3px;}
QSlider::handle:horizontal {background:#6c5ce7; width:18px; height:18px; margin:-6px 0; border-radius:9px;}
QSlider::sub-page:horizontal {background:#6c5ce7; border-radius:3px;}
"""
PROGRESS_CSS = """
QProgressBar {background:#1a1d2e; border:none; border-radius:6px; height:12px; text-align:center; color:#8a8ea8; font-size:9px;}
QProgressBar::chunk {background:qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #6c5ce7,stop:1 #a29bfe); border-radius:6px;}
"""
OPT_NORMAL = """QPushButton{background:#1e2235;color:#f0f0f5;border:1px solid #2a2f45;border-radius:10px;
    text-align:left;padding:14px 20px;font-size:13px;}
    QPushButton:hover{background:#262b42;border-color:#6c5ce7;}"""
OPT_SELECTED = """QPushButton{background:#2d2670;color:#f0f0f5;border:2px solid #6c5ce7;border-radius:10px;
    text-align:left;padding:14px 20px;font-size:13px;font-weight:bold;}"""
OPT_CORRECT = """QPushButton{background:#0d4b3a;color:#00cec9;border:2px solid #00b894;border-radius:10px;
    text-align:left;padding:14px 20px;font-size:13px;font-weight:bold;}"""
OPT_WRONG = """QPushButton{background:#4b1a1a;color:#ff7675;border:2px solid #d63031;border-radius:10px;
    text-align:left;padding:14px 20px;font-size:13px;font-weight:bold;}"""
OPT_DISABLED = """QPushButton{background:#1e2235;color:#555a73;border:1px solid #2a2f45;border-radius:10px;
    text-align:left;padding:14px 20px;font-size:13px;}"""

class MplCanvas(FigureCanvasQTAgg):
    def __init__(self, w=5, h=2.2):
        self.fig = Figure(figsize=(w, h), facecolor="#1e2235")
        self.ax = self.fig.add_subplot(111)
        self.ax.set_facecolor("#1e2235")
        for spine in self.ax.spines.values(): spine.set_color("#2a2f45")
        self.ax.tick_params(colors="#8a8ea8", labelsize=8)
        self.fig.subplots_adjust(left=0.1, right=0.95, top=0.9, bottom=0.15)
        super().__init__(self.fig)


class QuizApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Smart Quiz Performance Analyzer")
        self.setMinimumSize(1100, 700)
        self.setStyleSheet("QMainWindow{background:#0f1117;}")
        # State
        self.player = "User"
        self.history = []
        self.leaderboard = []
        try:
            if os.path.exists("quiz_data.json"):
                with open("quiz_data.json", "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.history = data.get("history", [])
                    self.leaderboard = data.get("leaderboard", [])
        except Exception as e:
            print(f"Error loading data: {e}")
            
        self.neg_marking = True
        self.timer_limit = 0
        self.diff_choice = None
        self.questions = []
        self.q_idx = 0
        self.score = 0.0
        self.max_score = 0.0
        self.correct = self.wrong_count = self.skip_count = self.timed_out = 0
        self.cat_stats = {}
        self.diff_stats = {1:{"c":0,"t":0},2:{"c":0,"t":0},3:{"c":0,"t":0}}
        self.q_results = []
        self.timer_remaining = 0
        self.quiz_timer = QTimer()
        self.quiz_timer.timeout.connect(self._tick)
        self.sel_opt = None
        self.opt_btns = {}
        # Layout
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0,0,0,0)
        main_layout.setSpacing(0)
        # Sidebar
        self.sidebar = QFrame()
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setStyleSheet(SIDEBAR_CSS)
        self.sidebar.setFixedWidth(220)
        sb_layout = QVBoxLayout(self.sidebar)
        sb_layout.setContentsMargins(0,0,0,0)
        sb_layout.setSpacing(0)
        # Logo
        logo_frame = QWidget()
        logo_layout = QVBoxLayout(logo_frame)
        logo_layout.setContentsMargins(0,20,0,15)
        logo_icon = QLabel("🧠")
        logo_icon.setAlignment(Qt.AlignCenter)
        logo_icon.setFont(QFont("Segoe UI", 28))
        logo_icon.setStyleSheet("color:#f0f0f5;")
        logo_title = QLabel("Quiz Analyzer")
        logo_title.setAlignment(Qt.AlignCenter)
        logo_title.setFont(QFont("Segoe UI", 15, QFont.Bold))
        logo_title.setStyleSheet("color:#f0f0f5;")
        logo_layout.addWidget(logo_icon)
        logo_layout.addWidget(logo_title)
        sb_layout.addWidget(logo_frame)
        # Separator
        sep = QFrame(); sep.setFrameShape(QFrame.HLine); sep.setStyleSheet("color:#2a2f45;")
        sb_layout.addWidget(sep)
        # Nav buttons
        self.nav_group = QButtonGroup(self)
        self.nav_btns = {}
        nav_items = [("🏠  Home","home"),("🎯  Start Quiz","config"),("📊  Performance","perf"),
                     ("📜  History","hist"),("🏆  Leaderboard","leaderboard"),("⚙️  Settings","settings")]
        for text, page in nav_items:
            btn = QPushButton(text)
            btn.setCheckable(True)
            btn.setStyleSheet(NAV_BTN)
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(lambda checked, p=page: self._nav(p))
            self.nav_group.addButton(btn)
            sb_layout.addWidget(btn)
            self.nav_btns[page] = btn
        sb_layout.addStretch()
        
        # User Box with Switch User feature
        user_bx = QVBoxLayout()
        user_bx.setSpacing(5)
        self.user_label = QLabel(f"👤 {self.player}")
        self.user_label.setStyleSheet("color:#f0f0f5; font-size:13px; font-weight:bold;")
        self.user_label.setAlignment(Qt.AlignCenter)
        b_sw = QPushButton("⮂ Switch User")
        b_sw.setStyleSheet("QPushButton{color:#6c5ce7;font-size:11px;border:none;background:transparent;padding-bottom:15px;}"
                           "QPushButton:hover{text-decoration:underline;color:#a29bfe;}")
        b_sw.setCursor(Qt.PointingHandCursor)
        b_sw.clicked.connect(self._switch_user)
        user_bx.addWidget(self.user_label)
        user_bx.addWidget(b_sw)
        sb_layout.addLayout(user_bx)
        
        main_layout.addWidget(self.sidebar)
        # Stacked content
        self.stack = QStackedWidget()
        self.stack.setStyleSheet("background:#0f1117;")
        main_layout.addWidget(self.stack)
        # Build pages
        self.pages = {}
        self._build_welcome()
        self._build_home()
        self._build_config()
        self._build_quiz()
        self._build_results()
        self._build_perf()
        self._build_hist()
        self._build_leaderboard()
        self._build_settings()
        self.stack.setCurrentWidget(self.pages["welcome"])
        self.nav_btns["home"].setChecked(True)

    def _switch_user(self):
        # Deselect sidebar nav highlights
        if self.nav_group.checkedButton():
            self.nav_group.setExclusive(False)
            self.nav_group.checkedButton().setChecked(False)
            self.nav_group.setExclusive(True)
        self.name_input.setText("")
        self.stack.setCurrentWidget(self.pages["welcome"])

    def _nav(self, page):
        if page in self.nav_btns:
            self.nav_btns[page].setChecked(True)
        if page == "home": self._refresh_home(); self.stack.setCurrentWidget(self.pages["home"])
        elif page == "config": self.stack.setCurrentWidget(self.pages["config"])
        elif page == "perf": self._refresh_perf(); self.stack.setCurrentWidget(self.pages["perf"])
        elif page == "hist": self._refresh_hist(); self.stack.setCurrentWidget(self.pages["hist"])
        elif page == "leaderboard": self._refresh_leaderboard(); self.stack.setCurrentWidget(self.pages["leaderboard"])
        elif page == "settings": self.stack.setCurrentWidget(self.pages["settings"])

    def _scroll_page(self):
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet(SCROLL_CSS)
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(30,20,30,20)
        layout.setSpacing(15)
        scroll.setWidget(content)
        self.stack.addWidget(scroll)
        return scroll, content, layout

    def _make_card(self, title, value, color, parent_layout):
        frame = QFrame()
        frame.setProperty("class","card")
        frame.setStyleSheet(f"""
            QFrame {{background:#1e2235; border:1px solid #2a2f45; border-radius:12px; padding:16px;}}
        """)
        fl = QHBoxLayout(frame)
        # Color bar
        bar = QFrame()
        bar.setFixedSize(4,50)
        bar.setStyleSheet(f"background:{color}; border-radius:2px;")
        fl.addWidget(bar)
        # Info
        info = QVBoxLayout()
        t = QLabel(title)
        t.setStyleSheet("color:#8a8ea8; font-size:11px; border:none;")
        v = QLabel(str(value))
        v.setStyleSheet(f"color:#f0f0f5; font-size:22px; font-weight:bold; border:none;")
        info.addWidget(t)
        info.addWidget(v)
        fl.addLayout(info)
        fl.addStretch()
        parent_layout.addWidget(frame)
        return v  # return value label for updates

    # ══════════ WELCOME ══════════
    def _build_welcome(self):
        page = QWidget()
        page.setStyleSheet("background:#0f1117;")
        layout = QVBoxLayout(page)
        layout.setAlignment(Qt.AlignCenter)
        icon = QLabel("🧠"); icon.setFont(QFont("Segoe UI",56)); icon.setAlignment(Qt.AlignCenter); icon.setStyleSheet("color:white;")
        title = QLabel("Welcome to Quiz Analyzer"); title.setFont(QFont("Segoe UI",26,QFont.Bold)); title.setAlignment(Qt.AlignCenter); title.setStyleSheet("color:#f0f0f5;")
        sub = QLabel("Enter your name to get started"); sub.setAlignment(Qt.AlignCenter); sub.setStyleSheet("color:#8a8ea8; font-size:13px;")
        self.name_input = QLineEdit(); self.name_input.setPlaceholderText("Your name..."); self.name_input.setMaximumWidth(350); self.name_input.setStyleSheet(INPUT_CSS)
        self.name_input.returnPressed.connect(self._set_name)
        btn = QPushButton("▶  Continue"); btn.setStyleSheet(BTN_PRIMARY); btn.setCursor(Qt.PointingHandCursor); btn.setMaximumWidth(350)
        btn.clicked.connect(self._set_name)
        layout.addWidget(icon); layout.addWidget(title); layout.addWidget(sub)
        layout.addSpacing(15); layout.addWidget(self.name_input, alignment=Qt.AlignCenter)
        layout.addSpacing(8); layout.addWidget(btn, alignment=Qt.AlignCenter)
        self.stack.addWidget(page)
        self.pages["welcome"] = page

    def _set_name(self):
        n = self.name_input.text().strip()
        if not n: QMessageBox.warning(self,"Required","Please enter your name."); return
        self.player = n
        self.user_label.setText(f"👤 {n}")
        self._refresh_home()
        self.stack.setCurrentWidget(self.pages["home"])
        self.nav_btns["home"].setChecked(True)

    # ══════════ HOME ══════════
    def _build_home(self):
        scroll, content, layout = self._scroll_page()
        self.pages["home"] = scroll
        # Header
        self.home_welcome = QLabel(f"Welcome back, {self.player}! 👋")
        self.home_welcome.setFont(QFont("Segoe UI",22,QFont.Bold)); self.home_welcome.setStyleSheet("color:#f0f0f5;")
        self.home_date = QLabel(time.strftime("%B %d, %Y • %I:%M %p"))
        self.home_date.setStyleSheet("color:#555a73; font-size:11px;")
        hdr = QHBoxLayout(); hdr.addWidget(self.home_welcome); hdr.addStretch(); hdr.addWidget(self.home_date)
        layout.addLayout(hdr)
        # Cards
        cards_layout = QHBoxLayout(); cards_layout.setSpacing(12)
        self.card_total = self._make_card("📝  Total Quizzes","0","#6c5ce7",cards_layout)
        self.card_avg = self._make_card("📊  Avg Score","0%","#00cec9",cards_layout)
        self.card_best = self._make_card("🏆  Best Score","0%","#fdcb6e",cards_layout)
        self.card_level = self._make_card("🎓  Level","—","#fd79a8",cards_layout)
        layout.addLayout(cards_layout)
        # Charts
        charts = QHBoxLayout(); charts.setSpacing(12)
        # Line chart
        lc_frame = QFrame(); lc_frame.setStyleSheet("QFrame{background:#1e2235;border:1px solid #2a2f45;border-radius:12px;padding:8px;}")
        lc_layout = QVBoxLayout(lc_frame)
        lc_title = QLabel("📈  Performance Over Time"); lc_title.setStyleSheet("color:#f0f0f5; font-size:13px; font-weight:bold; border:none;")
        self.line_canvas = MplCanvas()
        lc_layout.addWidget(lc_title); lc_layout.addWidget(self.line_canvas)
        charts.addWidget(lc_frame)
        # Bar chart
        bc_frame = QFrame(); bc_frame.setStyleSheet("QFrame{background:#1e2235;border:1px solid #2a2f45;border-radius:12px;padding:8px;}")
        bc_layout = QVBoxLayout(bc_frame)
        bc_title = QLabel("📊  Correct vs Incorrect"); bc_title.setStyleSheet("color:#f0f0f5; font-size:13px; font-weight:bold; border:none;")
        self.bar_canvas = MplCanvas()
        bc_layout.addWidget(bc_title); bc_layout.addWidget(self.bar_canvas)
        charts.addWidget(bc_frame)
        layout.addLayout(charts)
        # Recent Activity
        ra_label = QLabel("🕐  Recent Activity"); ra_label.setStyleSheet("color:#f0f0f5; font-size:14px; font-weight:bold;")
        layout.addWidget(ra_label)
        self.recent_table = QTableWidget(0,4)
        self.recent_table.setHorizontalHeaderLabels(["Date","Score","Percentage","Level"])
        self.recent_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.recent_table.setStyleSheet(TABLE_CSS)
        self.recent_table.setMaximumHeight(200)
        self.recent_table.verticalHeader().setVisible(False)
        self.recent_table.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.recent_table)
        # Action buttons
        btn_row = QHBoxLayout()
        b1 = QPushButton("🎯  Start New Quiz"); b1.setStyleSheet(BTN_PRIMARY); b1.setCursor(Qt.PointingHandCursor)
        b1.clicked.connect(lambda: self._nav("config"))
        b2 = QPushButton("📊  View Analysis"); b2.setStyleSheet(BTN_SECONDARY); b2.setCursor(Qt.PointingHandCursor)
        b2.clicked.connect(lambda: self._nav("perf"))
        btn_row.addWidget(b1); btn_row.addWidget(b2); btn_row.addStretch()
        layout.addLayout(btn_row)

    def _refresh_home(self):
        self.home_welcome.setText(f"Welcome back, {self.player}! 👋")
        self.home_date.setText(time.strftime("%B %d, %Y • %I:%M %p"))
        total = len(self.history)
        avg = sum(a["pct"] for a in self.history)/total if total else 0
        best = max((a["pct"] for a in self.history), default=0)
        level = "Advanced" if avg>=70 else ("Intermediate" if avg>=40 else "Beginner") if total else "—"
        self.card_total.setText(str(total))
        self.card_avg.setText(f"{avg:.1f}%")
        self.card_best.setText(f"{best:.1f}%")
        self.card_level.setText(level)
        # Line chart
        self.line_canvas.ax.clear()
        self.line_canvas.ax.set_facecolor("#1e2235")
        if self.history:
            pcts = [a["pct"] for a in self.history[-10:]]
            self.line_canvas.ax.plot(range(1,len(pcts)+1), pcts, color="#6c5ce7", marker="o", linewidth=2, markersize=5)
            self.line_canvas.ax.set_ylabel("%", color="#8a8ea8", fontsize=9)
            self.line_canvas.ax.grid(True, alpha=0.15, color="#8a8ea8")
        else:
            self.line_canvas.ax.text(0.5,0.5,"No data yet",ha="center",va="center",color="#555a73",fontsize=12,transform=self.line_canvas.ax.transAxes)
        self.line_canvas.draw()
        # Bar chart
        self.bar_canvas.ax.clear()
        self.bar_canvas.ax.set_facecolor("#1e2235")
        tc=sum(a["correct"] for a in self.history); tw=sum(a.get("wrong_count",a.get("wrong",0)) for a in self.history); ts=sum(a.get("skip_count",a.get("skipped",0)) for a in self.history)
        if tc+tw+ts>0:
            bars=self.bar_canvas.ax.bar(["Correct","Wrong","Skipped"],[tc,tw,ts],color=["#00cec9","#ff7675","#fdcb6e"],width=0.5,edgecolor="none")
            for b in bars: self.bar_canvas.ax.text(b.get_x()+b.get_width()/2,b.get_height()+0.3,str(int(b.get_height())),ha="center",color="#f0f0f5",fontsize=10)
            self.bar_canvas.ax.grid(axis="y",alpha=0.15,color="#8a8ea8")
        else:
            self.bar_canvas.ax.text(0.5,0.5,"No data yet",ha="center",va="center",color="#555a73",fontsize=12,transform=self.bar_canvas.ax.transAxes)
        self.bar_canvas.draw()
        # Recent table
        self.recent_table.setRowCount(0)
        for a in self.history[-5:][::-1]:
            r = self.recent_table.rowCount(); self.recent_table.insertRow(r)
            lv="Expert" if a["pct"]>=85 else ("Advanced" if a["pct"]>=70 else ("Intermediate" if a["pct"]>=55 else "Beginner"))
            for j,v in enumerate([a["time"],f"{a['score']:.1f}/{a['max']:.0f}",f"{a['pct']}%",lv]):
                self.recent_table.setItem(r,j,QTableWidgetItem(v))

    # ══════════ CONFIG ══════════
    def _build_config(self):
        scroll, content, layout = self._scroll_page()
        self.pages["config"] = scroll
        t = QLabel("⚙️  Quiz Configuration"); t.setFont(QFont("Segoe UI",20,QFont.Bold)); t.setStyleSheet("color:#f0f0f5;")
        s = QLabel("Customize your quiz settings"); s.setStyleSheet("color:#8a8ea8; font-size:12px;")
        layout.addWidget(t); layout.addWidget(s)
        # Difficulty
        df = QFrame(); df.setStyleSheet("QFrame{background:#1e2235;border:1px solid #2a2f45;border-radius:12px;padding:16px;}")
        dl = QVBoxLayout(df)
        dl.addWidget(QLabel("🎯  Difficulty")); dl.itemAt(0).widget().setStyleSheet("color:#f0f0f5;font-size:13px;font-weight:bold;border:none;")
        self.diff_group = QButtonGroup(self)
        for v,t2 in [(1,"Easy (+1, -0.25)"),(2,"Medium (+2, -0.5)"),(3,"Hard (+3, -1.0)"),(4,"Mixed (all)")]:
            rb = QRadioButton(t2); rb.setStyleSheet(RADIO_CSS)
            if v==4: rb.setChecked(True)
            rb.val = v; self.diff_group.addButton(rb); dl.addWidget(rb)
        layout.addWidget(df)
        # Timer
        tf = QFrame(); tf.setStyleSheet("QFrame{background:#1e2235;border:1px solid #2a2f45;border-radius:12px;padding:16px;}")
        tl = QVBoxLayout(tf)
        tl.addWidget(QLabel("⏱  Timer Per Question")); tl.itemAt(0).widget().setStyleSheet("color:#f0f0f5;font-size:13px;font-weight:bold;border:none;")
        self.timer_group = QButtonGroup(self)
        tr = QHBoxLayout()
        for v,t2 in [(0,"No Timer"),(15,"15 sec"),(30,"30 sec"),(60,"60 sec")]:
            rb = QRadioButton(t2); rb.setStyleSheet(RADIO_CSS)
            if v==0: rb.setChecked(True)
            rb.val = v; self.timer_group.addButton(rb); tr.addWidget(rb)
        tl.addLayout(tr); layout.addWidget(tf)
        # Negative marking
        nf = QFrame(); nf.setStyleSheet("QFrame{background:#1e2235;border:1px solid #2a2f45;border-radius:12px;padding:16px;}")
        nl = QVBoxLayout(nf)
        nl.addWidget(QLabel("📉  Negative Marking")); nl.itemAt(0).widget().setStyleSheet("color:#f0f0f5;font-size:13px;font-weight:bold;border:none;")
        self.neg_group = QButtonGroup(self)
        nr = QHBoxLayout()
        self.neg_on = QRadioButton("ON — Penalty applied"); self.neg_on.setStyleSheet(RADIO_CSS.replace("#c0c0d0","#ff7675")); self.neg_on.setChecked(True); self.neg_on.val=1
        self.neg_off = QRadioButton("OFF — No penalty"); self.neg_off.setStyleSheet(RADIO_CSS.replace("#c0c0d0","#00cec9")); self.neg_off.val=0
        self.neg_group.addButton(self.neg_on); self.neg_group.addButton(self.neg_off)
        nr.addWidget(self.neg_on); nr.addWidget(self.neg_off); nl.addLayout(nr); layout.addWidget(nf)
        # Questions input
        qf = QFrame(); qf.setStyleSheet("QFrame{background:#1e2235;border:1px solid #2a2f45;border-radius:12px;padding:16px;}")
        ql = QVBoxLayout(qf)
        ql.addWidget(QLabel("📝  Number of Questions:"))
        ql.itemAt(0).widget().setStyleSheet("color:#f0f0f5;font-size:13px;font-weight:bold;border:none;")
        self.q_spin = QSpinBox()
        self.q_spin.setRange(5, 50)
        self.q_spin.setValue(10)
        self.q_spin.setStyleSheet("QSpinBox{background:#12141e;color:#f0f0f5;border:1px solid #2a2f45;border-radius:8px;padding:8px 14px;font-size:14px;}")
        ql.addWidget(self.q_spin); layout.addWidget(qf)
        
        # Action Controls
        layout.addSpacing(15)
        ctrl_layout = QHBoxLayout()
        btn_reset = QPushButton("🔄  Reset to Default"); btn_reset.setStyleSheet(BTN_SECONDARY); btn_reset.setCursor(Qt.PointingHandCursor)
        btn_reset.clicked.connect(self._reset_config)
        btn_start = QPushButton("▶  Start Quiz"); btn_start.setStyleSheet(BTN_PRIMARY); btn_start.setCursor(Qt.PointingHandCursor)
        btn_start.clicked.connect(self._begin_quiz)
        
        ctrl_layout.addWidget(btn_reset)
        ctrl_layout.addStretch()
        ctrl_layout.addWidget(btn_start)
        layout.addLayout(ctrl_layout)
        layout.addStretch()

    def _reset_config(self):
        for rb in self.diff_group.buttons():
            if rb.val == 4: rb.setChecked(True)
        for rb in self.timer_group.buttons():
            if rb.val == 0: rb.setChecked(True)
        self.neg_on.setChecked(True)
        self.q_spin.setValue(10)

    def _begin_quiz(self):
        sel = self.diff_group.checkedButton()
        d = sel.val if sel else 4
        self.diff_choice = d if d in (1,2,3) else None
        sel_t = self.timer_group.checkedButton()
        self.timer_limit = sel_t.val if sel_t else 0
        self.neg_marking = self.neg_on.isChecked()
        pool = [q for q in QUESTIONS if self.diff_choice is None or q["diff"]==self.diff_choice]
        random.shuffle(pool)
        
        req_n = self.q_spin.value()
        if req_n > len(pool):
            QMessageBox.warning(self, "Not Enough Questions", f"Only {len(pool)} questions available for the selected difficulty.\nPlease reduce the number of questions or select a different difficulty.")
            return
            
        n = req_n
        if n==0: QMessageBox.warning(self,"Empty","No questions found."); return
        self.questions = pool[:n]; self.q_idx=0; self.score=0.0; self.max_score=0.0
        self.correct=0; self.wrong_count=0; self.skip_count=0; self.timed_out=0
        self.cat_stats={}; self.diff_stats={1:{"c":0,"t":0},2:{"c":0,"t":0},3:{"c":0,"t":0}}
        self.q_results=[]; self.sel_opt=None
        self.user_answers = [None]*n  # track user selections for each question
        self._show_question()

    # ══════════ QUIZ ══════════
    def _build_quiz(self):
        scroll, content, layout = self._scroll_page()
        self.pages["quiz"] = scroll
        self.quiz_layout = layout
        self.quiz_content = content

    def _clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            w = item.widget()
            l = item.layout()
            if w: w.setParent(None); w.deleteLater()
            elif l: self._clear_layout(l)

    def _show_question(self):
        self.quiz_timer.stop()
        self._clear_layout(self.quiz_layout)
        q = self.questions[self.q_idx]; d = q["diff"]; m = MARKS[d]
        total = len(self.questions)
        # Only add marks on first visit
        expected = sum(MARKS[self.questions[i]["diff"]] for i in range(self.q_idx+1))
        self.max_score = expected
        self.sel_opt = self.user_answers[self.q_idx] if hasattr(self,'user_answers') else None
        self.opt_btns = {}

        # ── HEADER: "Quiz in Progress" + score ──
        header_frame = QFrame()
        header_frame.setStyleSheet("QFrame{background:#1a1d2e;border:1px solid #2a2f45;border-radius:10px;padding:12px 18px;}")
        header_layout = QHBoxLayout(header_frame); header_layout.setContentsMargins(12,8,12,8)
        title_lbl = QLabel("📝  Quiz in Progress")
        title_lbl.setStyleSheet("color:#f0f0f5;font-size:16px;font-weight:bold;border:none;")
        progress_txt = QLabel(f"Question {self.q_idx+1} of {total}")
        progress_txt.setStyleSheet("color:#a29bfe;font-size:13px;border:none;")
        score_lbl = QLabel(f"⭐ Score: {self.score:.1f}")
        score_lbl.setStyleSheet("color:#00cec9;font-size:13px;font-weight:bold;border:none;")
        header_layout.addWidget(title_lbl); header_layout.addStretch()
        header_layout.addWidget(progress_txt); header_layout.addSpacing(20)
        header_layout.addWidget(score_lbl)
        self.quiz_layout.addWidget(header_frame)

        # ── PROGRESS BAR (QProgressBar) ──
        pbar = QProgressBar()
        pbar.setRange(0, total); pbar.setValue(self.q_idx)
        pbar.setFormat(f"{int(self.q_idx/total*100)}%")
        pbar.setStyleSheet(PROGRESS_CSS); pbar.setFixedHeight(14)
        self.quiz_layout.addWidget(pbar)

        # ── TAGS: difficulty, category, marks ──
        tags = QHBoxLayout(); tags.setSpacing(8)
        dc = {1:"#00cec9", 2:"#fdcb6e", 3:"#ff7675"}
        diff_lbl = QLabel(f"  {DIFF_LABELS[d]}  ")
        diff_lbl.setStyleSheet(f"background:{dc[d]};color:#000;padding:4px 12px;border-radius:6px;font-size:10px;font-weight:bold;")
        cat_lbl = QLabel(f"  {q['cat']}  ")
        cat_lbl.setStyleSheet("background:#6c5ce7;color:white;padding:4px 12px;border-radius:6px;font-size:10px;")
        pen_txt = f"+{m} / −{PENALTY[d]}" if self.neg_marking else f"+{m} / no penalty"
        pen_lbl = QLabel(pen_txt); pen_lbl.setStyleSheet("color:#8a8ea8;font-size:11px;")
        tags.addWidget(diff_lbl); tags.addWidget(cat_lbl); tags.addStretch(); tags.addWidget(pen_lbl)
        self.quiz_layout.addLayout(tags)

        # ── TIMER ──
        if self.timer_limit > 0:
            self.timer_remaining = self.timer_limit
            timer_frame = QFrame()
            timer_frame.setStyleSheet("QFrame{background:#1a1d2e;border-radius:8px;padding:6px;}")
            tfl = QHBoxLayout(timer_frame); tfl.setContentsMargins(0,0,0,0)
            self.timer_label = QLabel(f"⏱  {self.timer_limit}s")
            self.timer_label.setAlignment(Qt.AlignCenter)
            self.timer_label.setStyleSheet("color:#00cec9;font-size:22px;font-weight:bold;border:none;")
            tfl.addStretch(); tfl.addWidget(self.timer_label); tfl.addStretch()
            self.quiz_layout.addWidget(timer_frame)
            self.quiz_timer.start(1000)

        # ── QUESTION DISPLAY ──
        qf = QFrame()
        qf.setStyleSheet("QFrame{background:#1e2235;border:1px solid #2a2f45;border-radius:14px;padding:22px;}")
        qfl = QVBoxLayout(qf)
        q_num = QLabel(f"Question {self.q_idx+1}")
        q_num.setStyleSheet("color:#6c5ce7;font-size:11px;font-weight:bold;border:none;")
        qt = QLabel(q["q"]); qt.setWordWrap(True)
        qt.setStyleSheet("color:#f0f0f5;font-size:15px;border:none;padding:4px 0;")
        qt.setMinimumHeight(40)
        qfl.addWidget(q_num); qfl.addWidget(qt)
        self.quiz_layout.addWidget(qf)

        # ── OPTIONS ──
        opts_label = QLabel("Select your answer:")
        opts_label.setStyleSheet("color:#8a8ea8;font-size:11px;margin-top:4px;")
        self.quiz_layout.addWidget(opts_label)
        for key in "ABCD":
            btn = QPushButton(f"   {key}     {q['opts'][key]}")
            btn.setStyleSheet(OPT_NORMAL)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setMinimumHeight(48)
            btn.clicked.connect(lambda checked, k=key: self._select(k))
            self.quiz_layout.addWidget(btn)
            self.opt_btns[key] = btn
        # Restore previous selection if navigating back
        if self.sel_opt:
            self.opt_btns[self.sel_opt].setStyleSheet(OPT_SELECTED)

        # ── NAVIGATION CONTROLS ──
        nav = QHBoxLayout(); nav.setSpacing(10)
        skip_btn = QPushButton("⏭  Skip")
        skip_btn.setStyleSheet(BTN_SECONDARY); skip_btn.setCursor(Qt.PointingHandCursor)
        skip_btn.clicked.connect(self._skip)
        is_last = (self.q_idx == total - 1)
        submit_text = "🏁  Submit Quiz" if is_last else "✓  Submit & Next"
        self.submit_btn = QPushButton(submit_text)
        btn_css = BTN_PRIMARY.replace("#6c5ce7","#00b894").replace("#7d6ff0","#00d4aa").replace("#5a4bd6","#009e7e") if is_last else BTN_PRIMARY
        self.submit_btn.setStyleSheet(btn_css)
        self.submit_btn.setCursor(Qt.PointingHandCursor)
        self.submit_btn.setEnabled(self.sel_opt is not None)
        self.submit_btn.clicked.connect(self._submit)
        nav.addWidget(skip_btn); nav.addStretch(); nav.addWidget(self.submit_btn)
        self.quiz_layout.addLayout(nav)
        self.quiz_layout.addStretch()
        self.stack.setCurrentWidget(self.pages["quiz"])

    def _select(self, key):
        self.sel_opt = key
        if hasattr(self, 'user_answers'): self.user_answers[self.q_idx] = key
        for k, b in self.opt_btns.items():
            b.setStyleSheet(OPT_SELECTED if k == key else OPT_NORMAL)
        self.submit_btn.setEnabled(True)

    def _tick(self):
        self.timer_remaining -= 1
        if self.timer_remaining <= 0:
            self.quiz_timer.stop(); self._timeout(); return
        c = "#00cec9" if self.timer_remaining>self.timer_limit*0.3 else ("#fdcb6e" if self.timer_remaining>self.timer_limit*0.1 else "#ff7675")
        self.timer_label.setStyleSheet(f"color:{c};font-size:20px;font-weight:bold;")
        self.timer_label.setText(f"⏱ {self.timer_remaining}s")

    def _init_cat(self,cat):
        if cat not in self.cat_stats: self.cat_stats[cat]={"c":0,"w":0,"s":0,"t":0}

    def _timeout(self):
        q=self.questions[self.q_idx]; d=q["diff"]; cat=q["cat"]
        self._init_cat(cat); self.cat_stats[cat]["t"]+=1; self.diff_stats[d]["t"]+=1
        self.timed_out+=1; self.wrong_count+=1
        pen=PENALTY[d] if self.neg_marking else 0; self.score-=pen
        self.cat_stats[cat]["w"]+=1
        self.q_results.append({"q":q["q"],"yours":"TIMEOUT","correct":q["ans"],"cat":cat,"diff":d,"status":"TIMED OUT","change":-pen})
        self._show_feedback(f"⏰ Time's up! Answer: {q['ans']}","#ff7675")

    def _skip(self):
        self.quiz_timer.stop()
        q=self.questions[self.q_idx]; cat=q["cat"]
        self._init_cat(cat); self.cat_stats[cat]["t"]+=1; self.diff_stats[q["diff"]]["t"]+=1
        self.skip_count+=1; self.cat_stats[cat]["s"]+=1
        self.q_results.append({"q":q["q"],"yours":"SKIP","correct":q["ans"],"cat":cat,"diff":q["diff"],"status":"SKIPPED","change":0})
        self._show_feedback(f"⏭ Skipped. Answer: {q['ans']}","#fdcb6e")

    def _submit(self):
        if not self.sel_opt: return
        self.quiz_timer.stop()
        q=self.questions[self.q_idx]; d=q["diff"]; cat=q["cat"]
        self._init_cat(cat); self.cat_stats[cat]["t"]+=1; self.diff_stats[d]["t"]+=1
        if self.sel_opt==q["ans"]:
            self.correct+=1; self.score+=MARKS[d]; self.cat_stats[cat]["c"]+=1; self.diff_stats[d]["c"]+=1
            self.q_results.append({"q":q["q"],"yours":self.sel_opt,"correct":q["ans"],"cat":cat,"diff":d,"status":"CORRECT","change":MARKS[d]})
            self.opt_btns[self.sel_opt].setStyleSheet(OPT_CORRECT)
            self._show_feedback(f"✓ Correct! +{MARKS[d]} marks","#00cec9")
        else:
            self.wrong_count+=1; pen=PENALTY[d] if self.neg_marking else 0; self.score-=pen
            self.cat_stats[cat]["w"]+=1
            self.q_results.append({"q":q["q"],"yours":self.sel_opt,"correct":q["ans"],"cat":cat,"diff":d,"status":"WRONG","change":-pen})
            self.opt_btns[self.sel_opt].setStyleSheet(OPT_WRONG)
            self.opt_btns[q["ans"]].setStyleSheet(OPT_CORRECT)
            msg=f"✗ Wrong! Answer: {q['ans']}"
            if pen>0: msg+=f" (-{pen})"
            self._show_feedback(msg,"#ff7675")

    def _show_feedback(self, msg, color):
        for k, b in self.opt_btns.items(): b.setEnabled(False)
        self.submit_btn.setEnabled(False)
        # Feedback banner
        fb_frame = QFrame()
        fb_frame.setStyleSheet(f"QFrame{{background:#1a1d2e;border:2px solid {color};border-radius:10px;padding:12px;}}")
        fb_layout = QHBoxLayout(fb_frame); fb_layout.setContentsMargins(16,8,16,8)
        fb_icon = QLabel("✅" if "Correct" in msg else ("⏭" if "Skip" in msg else "❌"))
        fb_icon.setStyleSheet(f"font-size:22px;border:none;")
        fb_text = QLabel(msg)
        fb_text.setStyleSheet(f"color:{color};font-size:14px;font-weight:bold;border:none;")
        fb_text.setWordWrap(True)
        fb_layout.addWidget(fb_icon); fb_layout.addWidget(fb_text); fb_layout.addStretch()
        self.quiz_layout.insertWidget(self.quiz_layout.count()-1, fb_frame)
        QTimer.singleShot(1200, self._next_q)

    def _next_q(self):
        self.q_idx+=1
        if self.q_idx<len(self.questions): self._show_question()
        else: self._finish()

    # ══════════ RESULTS ══════════
    def _build_results(self):
        scroll, content, layout = self._scroll_page()
        self.pages["results"] = scroll
        self.results_layout = layout

    def _finish(self):
        self.quiz_timer.stop()
        pct = max((self.score/self.max_score*100) if self.max_score>0 else 0, 0)
        dl = DIFF_LABELS.get(self.diff_choice,"Mixed")
        attempt = {"player":self.player,"score":self.score,"max":self.max_score,"pct":round(pct,2),
                   "correct":self.correct,"wrong":self.wrong_count,"skipped":self.skip_count,
                   "timed_out":self.timed_out,"total":len(self.questions),"cat_stats":self.cat_stats,
                   "diff_stats":self.diff_stats,"q_results":self.q_results,"diff_label":dl,
                   "timer":self.timer_limit,"neg_marking":self.neg_marking,"time":time.strftime("%Y-%m-%d %H:%M:%S")}
        self.history.append(attempt)
        self.leaderboard.append((self.player,self.score,self.max_score,round(pct,2),attempt["time"]))
        self.leaderboard.sort(key=lambda x:(-x[3],-x[1]))
        self._save_data()
        
        # Clear and rebuild results
        self._clear_layout(self.results_layout)
        
        # ── 1. HEADER SECTION ──
        h_frame = QFrame()
        hl = QVBoxLayout(h_frame); hl.setAlignment(Qt.AlignCenter)
        t = QLabel("🎉  Quiz Completed!"); t.setFont(QFont("Segoe UI",26,QFont.Bold)); t.setStyleSheet("color:#f0f0f5;")
        sub = QLabel("Here is your performance summary"); sub.setStyleSheet("color:#8a8ea8;font-size:14px;")
        t.setAlignment(Qt.AlignCenter); sub.setAlignment(Qt.AlignCenter)
        hl.addWidget(t); hl.addWidget(sub)
        self.results_layout.addWidget(h_frame)
        
        # Determine performance level & color
        if pct >= 85: level = "Advanced"; color = "#00cec9"; msg = "Outstanding! Strong understanding of advanced concepts."
        elif pct >= 60: level = "Intermediate"; color = "#fdcb6e"; msg = "Good effort! Needs some review on tougher topics."
        else: level = "Beginner"; color = "#ff7675"; msg = "Keep practicing! Start with easier difficulties to build fundamentals."

        # ── 2. SCORE SUMMARY SECTION ──
        sc_frame = QFrame()
        sc_frame.setStyleSheet(f"QFrame{{background:#1e2235;border:1px solid #2a2f45;border-radius:12px;padding:20px;}}")
        sl = QVBoxLayout(sc_frame)
        
        # Score, Pct, Level labels in a grid
        stats_rl = QHBoxLayout()
        # Total
        vf = QVBoxLayout()
        v_lbl = QLabel(f"{self.score:.1f} / {self.max_score:.0f}"); v_lbl.setFont(QFont("Segoe UI",24,QFont.Bold)); v_lbl.setStyleSheet(f"color:{color};border:none;")
        v_title = QLabel("Total Score"); v_title.setStyleSheet("color:#8a8ea8;font-size:12px;border:none;")
        vf.addWidget(v_lbl); vf.addWidget(v_title); stats_rl.addLayout(vf)
        
        # Pct
        pf = QVBoxLayout()
        p_lbl = QLabel(f"{pct:.1f}%"); p_lbl.setFont(QFont("Segoe UI",24,QFont.Bold)); p_lbl.setStyleSheet(f"color:#f0f0f5;border:none;")
        p_title = QLabel("Accuracy"); p_title.setStyleSheet("color:#8a8ea8;font-size:12px;border:none;")
        pf.addWidget(p_lbl); pf.addWidget(p_title); stats_rl.addLayout(pf)
        
        # Level
        lf = QVBoxLayout()
        l_lbl = QLabel(level); l_lbl.setFont(QFont("Segoe UI",24,QFont.Bold)); l_lbl.setStyleSheet(f"color:{color};border:none;")
        l_title = QLabel("Performance Level"); l_title.setStyleSheet("color:#8a8ea8;font-size:12px;border:none;")
        lf.addWidget(l_lbl); lf.addWidget(l_title); stats_rl.addLayout(lf)
        sl.addLayout(stats_rl)
        
        # ── 3. PERFORMANCE VISUALIZATION (QProgressBar) ──
        sl.addSpacing(15)
        pbar = QProgressBar()
        pbar.setRange(0, 100); pbar.setValue(int(pct))
        pbar.setFormat(f"{int(pct)}%")
        pbar.setStyleSheet(PROGRESS_CSS.replace("#6c5ce7", color).replace("#a29bfe", color))
        pbar.setFixedHeight(18)
        sl.addWidget(pbar)
        
        # Sub-stats breakdown
        stats_row = QHBoxLayout(); stats_row.setSpacing(10)
        for label,val,c2 in [("✓ Correct",self.correct,"#00cec9"),("✗ Wrong",self.wrong_count,"#ff7675"),("⏭ Skipped",self.skip_count,"#fdcb6e")]:
            f = QFrame(); f.setStyleSheet("QFrame{background:#1a1d2e;border-radius:8px;padding:10px;}")
            fl = QHBoxLayout(f)
            l = QLabel(label); l.setStyleSheet(f"color:{c2};font-size:13px;font-weight:bold;border:none;")
            v = QLabel(str(val)); v.setFont(QFont("Segoe UI",14,QFont.Bold)); v.setStyleSheet(f"color:#f0f0f5;border:none;")
            fl.addWidget(l); fl.addStretch(); fl.addWidget(v); stats_row.addWidget(f)
        sl.addSpacing(10); sl.addLayout(stats_row)
        self.results_layout.addWidget(sc_frame)
        
        # ── 4. FEEDBACK SECTION ──
        fb_frame = QFrame()
        fb_frame.setStyleSheet(f"QFrame{{background:#1a1d2e;border:1px solid #2a2f45;border-left:4px solid {color};border-radius:8px;padding:15px;}}")
        fbl = QVBoxLayout(fb_frame)
        fb_title = QLabel("💡  Performance Feedback"); fb_title.setStyleSheet("color:#f0f0f5;font-weight:bold;font-size:13px;border:none;")
        fb_text = QLabel(msg); fb_text.setWordWrap(True); fb_text.setStyleSheet("color:#8a8ea8;font-size:13px;border:none;margin-top:5px;")
        fbl.addWidget(fb_title); fbl.addWidget(fb_text)
        self.results_layout.addWidget(fb_frame)

        # ── 5. ACTION BUTTONS ──
        br = QHBoxLayout()
        # Button 1: Review Answers (maps to History / detailed log)
        b0 = QPushButton("📜  Review Answers"); b0.setStyleSheet(BTN_SECONDARY); b0.setCursor(Qt.PointingHandCursor); b0.clicked.connect(lambda: self._nav("hist"))
        # Button 2: Detailed Analysis (maps to Performance)
        b1 = QPushButton("📊  View Analysis"); b1.setStyleSheet(BTN_SECONDARY); b1.setCursor(Qt.PointingHandCursor); b1.clicked.connect(lambda: self._nav("perf"))
        # Button 3: Start New Quiz (maps to Config)
        b2 = QPushButton("🎯  Start New Quiz"); b2.setStyleSheet(BTN_PRIMARY); b2.setCursor(Qt.PointingHandCursor); b2.clicked.connect(lambda: self._nav("config"))
        br.addWidget(b0); br.addWidget(b1); br.addWidget(b2); self.results_layout.addLayout(br)
        
        self.results_layout.addStretch()
        self.stack.setCurrentWidget(self.pages["results"])

    def _save_data(self):
        try:
            with open("quiz_data.json", "w", encoding="utf-8") as f:
                json.dump({"history": self.history, "leaderboard": self.leaderboard}, f, indent=4)
        except Exception as e:
            print(f"Error saving data: {e}")

    # ══════════ PERFORMANCE ══════════
    def _build_perf(self):
        scroll, content, layout = self._scroll_page()
        self.pages["perf"] = scroll
        self.perf_layout = layout
        self.perf_content = content

    def _clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            w = item.widget(); l = item.layout()
            if w: w.setParent(None); w.deleteLater()
            elif l: self._clear_layout(l)

    def _refresh_perf(self):
        self._clear_layout(self.perf_layout)
        
        # ── 1. HEADER SECTION ──
        h_frame = QFrame()
        hl = QVBoxLayout(h_frame); hl.setContentsMargins(0,0,0,10)
        t = QLabel("📊  Performance Analysis"); t.setFont(QFont("Segoe UI",22,QFont.Bold)); t.setStyleSheet("color:#f0f0f5;")
        sub = QLabel("Detailed insights from your quiz attempts"); sub.setStyleSheet("color:#8a8ea8;font-size:13px;")
        hl.addWidget(t); hl.addWidget(sub)
        self.perf_layout.addWidget(h_frame)
        
        user_history = [a for a in self.history if a.get("player") == self.player]
        
        if not user_history:
            self.perf_layout.addWidget(QLabel("No data yet. Take a quiz first to see your analysis!")); 
            self.perf_layout.addStretch()
            return
            
        # Global stats calculation
        total_q = sum(a["total"] for a in user_history)
        tot_c = sum(a["correct"] for a in user_history)
        tot_w = sum(a["wrong"] for a in user_history) + sum(a.get("timed_out",0) for a in user_history)
        tot_s = sum(a["skipped"] for a in user_history)
        ovr_acc = (tot_c / total_q * 100) if total_q > 0 else 0

        # ── 2. OVERALL PERFORMANCE SUMMARY ──
        sum_layout = QHBoxLayout(); sum_layout.setSpacing(12)
        for label,val,color in [("Total Questions",total_q,"#6c5ce7"),("Correct Answers",tot_c,"#00cec9"),
                               ("Incorrect Answers",tot_w,"#ff7675"),("Overall Accuracy",f"{ovr_acc:.1f}%","#fdcb6e")]:
            f = QFrame(); f.setStyleSheet("QFrame{background:#1e2235;border:1px solid #2a2f45;border-radius:10px;padding:15px;}")
            fl = QVBoxLayout(f)
            v = QLabel(str(val)); v.setFont(QFont("Segoe UI",22,QFont.Bold)); v.setStyleSheet(f"color:{color};border:none;"); v.setAlignment(Qt.AlignCenter)
            l = QLabel(label); l.setStyleSheet("color:#8a8ea8;font-size:11px;border:none;font-weight:bold;"); l.setAlignment(Qt.AlignCenter)
            fl.addWidget(v); fl.addWidget(l); sum_layout.addWidget(f)
        self.perf_layout.addLayout(sum_layout)
        
        # ── 3. VISUAL ANALYTICS ──
        charts_layout = QHBoxLayout()
        # Line Chart (Trend)
        lc_f = QFrame(); lc_f.setStyleSheet("QFrame{background:#1e2235;border:1px solid #2a2f45;border-radius:10px;padding:5px;}")
        lcl = QVBoxLayout(lc_f)
        lcl.addWidget(QLabel("📉 Accuracy Trend")); lcl.itemAt(0).widget().setStyleSheet("color:#f0f0f5;font-weight:bold;font-size:12px;border:none;")
        lc_canvas = MplCanvas(w=4,h=2); ax_l=lc_canvas.ax
        pcts=[a["pct"] for a in user_history]; ax_l.plot(range(1,len(pcts)+1),pcts,color="#6c5ce7",marker="o",linewidth=2)
        ax_l.grid(True,alpha=0.15,color="#8a8ea8"); lc_canvas.draw()
        lcl.addWidget(lc_canvas); charts_layout.addWidget(lc_f)
        
        # Bar Chart (C/W/S)
        bc_f = QFrame(); bc_f.setStyleSheet("QFrame{background:#1e2235;border:1px solid #2a2f45;border-radius:10px;padding:5px;}")
        bcl = QVBoxLayout(bc_f)
        bcl.addWidget(QLabel("📊 Answer Distribution")); bcl.itemAt(0).widget().setStyleSheet("color:#f0f0f5;font-weight:bold;font-size:12px;border:none;")
        bc_canvas = MplCanvas(w=4,h=2); ax_b=bc_canvas.ax
        ax_b.bar(["Corr","Incor","Skip"],[tot_c,tot_w,tot_s],color=["#00cec9","#ff7675","#fdcb6e"])
        ax_b.grid(axis="y",alpha=0.15,color="#8a8ea8"); bc_canvas.draw()
        bcl.addWidget(bc_canvas); charts_layout.addWidget(bc_f)
        self.perf_layout.addLayout(charts_layout)

        # ── 4. TOPIC-WISE BREAKDOWN ──
        all_cats={}
        for a in user_history:
            for cat,s in a["cat_stats"].items():
                if cat not in all_cats: all_cats[cat]={"c":0,"t":0}
                all_cats[cat]["c"]+=s["c"]; all_cats[cat]["t"]+=s["t"]
        
        cat_lbl = QLabel("📋  Topic-wise Breakdown"); cat_lbl.setStyleSheet("color:#f0f0f5;font-size:14px;font-weight:bold;margin-top:10px;")
        self.perf_layout.addWidget(cat_lbl)
        
        table = QTableWidget(len(all_cats), 4)
        table.setHorizontalHeaderLabels(["Topic", "Total Questions", "Correct Answers", "Accuracy %"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.setStyleSheet(TABLE_CSS); table.verticalHeader().setVisible(False); table.setEditTriggers(QTableWidget.NoEditTriggers)
        table.setMaximumHeight(35 + (30 * len(all_cats)))
        
        strengths=[]; weaknesses=[]
        for r, (cat, s) in enumerate(sorted(all_cats.items())):
            acc = (s["c"]/s["t"]*100) if s["t"]>0 else 0
            if acc >= 75: strengths.append(cat)
            elif acc <= 50 and s["t"]>0: weaknesses.append(cat)
            
            table.setItem(r,0,QTableWidgetItem(cat))
            table.setItem(r,1,QTableWidgetItem(str(s["t"])))
            table.setItem(r,2,QTableWidgetItem(str(s["c"])))
            pi = QTableWidgetItem(f"{acc:.1f}%"); pi.setForeground(QColor("#00cec9" if acc>=75 else ("#ff7675" if acc<=50 else "#fdcb6e")))
            table.setItem(r,3,pi)
        self.perf_layout.addWidget(table)
        
        # ── 5. STRENGTHS & WEAKNESSES ──
        sw_layout = QHBoxLayout(); sw_layout.setSpacing(15)
        # Strengths
        sf = QFrame(); sf.setStyleSheet("QFrame{background:#1a1d2e;border:1px solid #2a2f45;border-top:3px solid #00cec9;border-radius:8px;padding:12px;}")
        sfl = QVBoxLayout(sf)
        sfl.addWidget(QLabel("💪 Your Strengths")); sfl.itemAt(0).widget().setStyleSheet("color:#00cec9;font-weight:bold;font-size:13px;border:none;")
        str_text = " • " + "\n • ".join(strengths) if strengths else "Keep practicing to build your strengths!"
        s_list = QLabel(str_text); s_list.setStyleSheet("color:#f0f0f5;font-size:12px;border:none;"); sfl.addWidget(s_list)
        sfl.addStretch(); sw_layout.addWidget(sf)
        
        # Weaknesses
        wf = QFrame(); wf.setStyleSheet("QFrame{background:#1a1d2e;border:1px solid #2a2f45;border-top:3px solid #ff7675;border-radius:8px;padding:12px;}")
        wfl = QVBoxLayout(wf)
        wfl.addWidget(QLabel("📉 Areas for Improvement")); wfl.itemAt(0).widget().setStyleSheet("color:#ff7675;font-weight:bold;font-size:13px;border:none;")
        wk_text = " • " + "\n • ".join(weaknesses) if weaknesses else "Great job! No major weaknesses detected."
        w_list = QLabel(wk_text); w_list.setStyleSheet("color:#f0f0f5;font-size:12px;border:none;"); wfl.addWidget(w_list)
        wfl.addStretch(); sw_layout.addWidget(wf)
        self.perf_layout.addLayout(sw_layout)

        # ── 6. RECOMMENDATIONS ──
        rf = QFrame(); rf.setStyleSheet("QFrame{background:#2d2670;border-left:4px solid #6c5ce7;border-radius:8px;padding:15px;margin-top:10px;}")
        rfl = QVBoxLayout(rf)
        rfl.addWidget(QLabel("💡 Recommendations")); rfl.itemAt(0).widget().setStyleSheet("color:#a29bfe;font-weight:bold;font-size:13px;border:none;")
        
        recs = []
        if weaknesses: recs.append(f"Focus your next session heavily on: {', '.join(weaknesses)}.")
        if tot_s > total_q * 0.1: recs.append("You are skipping quite a few questions. Try eliminating obvious wrong options to take an educated guess.")
        if tot_w > total_q * 0.4: recs.append("Your incorrect rate is high. Make sure to read questions fully and consider dropping the difficulty level temporarily.")
        if not recs: recs.append("Excellent consistency! Try testing yourself against a timer or increasing the difficulty to maintain your edge.")
        
        rlbl = QLabel("\n".join("- " + r for r in recs)); rlbl.setWordWrap(True); rlbl.setStyleSheet("color:#f0f0f5;font-size:12px;border:none;margin-top:4px;")
        rfl.addWidget(rlbl)
        self.perf_layout.addWidget(rf)
        
        # ── 7. ACTION CONTROLS ──
        self.perf_layout.addSpacing(15)
        ctrl_layout = QHBoxLayout()
        b_dash = QPushButton("🏠  Back to Dashboard"); b_dash.setStyleSheet(BTN_SECONDARY); b_dash.setCursor(Qt.PointingHandCursor)
        b_dash.clicked.connect(lambda: self._nav("home"))
        b_retake = QPushButton("🔄  Retake Quiz"); b_retake.setStyleSheet(BTN_PRIMARY); b_retake.setCursor(Qt.PointingHandCursor)
        b_retake.clicked.connect(lambda: self._nav("config"))
        b_export = QPushButton("📥  Export Report"); b_export.setStyleSheet(BTN_SECONDARY.replace("#1e2235","#262b42")); b_export.setCursor(Qt.PointingHandCursor)
        b_export.clicked.connect(lambda: QMessageBox.information(self,"Export","Detailed PDF report exported successfully! (Demo Layout)"))
        
        ctrl_layout.addWidget(b_dash); ctrl_layout.addWidget(b_export); ctrl_layout.addStretch(); ctrl_layout.addWidget(b_retake)
        self.perf_layout.addLayout(ctrl_layout)
        self.perf_layout.addStretch()

    # ══════════ HISTORY ══════════
    def _build_hist(self):
        scroll, content, layout = self._scroll_page()
        self.pages["hist"] = scroll
        self.hist_layout = layout

    def _refresh_hist(self):
        while self.hist_layout.count():
            item = self.hist_layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        t = QLabel("📜  Quiz History"); t.setFont(QFont("Segoe UI",20,QFont.Bold)); t.setStyleSheet("color:#f0f0f5;")
        self.hist_layout.addWidget(t)
        if not self.history:
            self.hist_layout.addWidget(QLabel("No attempts yet.")); return
        table = QTableWidget(len(self.history),7)
        table.setHorizontalHeaderLabels(["#","Date","Player","Difficulty","Score","Percentage","Level"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.setStyleSheet(TABLE_CSS); table.verticalHeader().setVisible(False); table.setEditTriggers(QTableWidget.NoEditTriggers)
        for i,a in enumerate(self.history[::-1]):
            lv="Expert" if a["pct"]>=85 else ("Advanced" if a["pct"]>=70 else ("Intermediate" if a["pct"]>=55 else "Beginner"))
            for j,v in enumerate([str(i+1),a["time"],a["player"],a["diff_label"],f"{a['score']:.1f}/{a['max']:.0f}",f"{a['pct']}%",lv]):
                table.setItem(i,j,QTableWidgetItem(v))
        self.hist_layout.addWidget(table)
        self.hist_layout.addStretch()

    # ══════════ LEADERBOARD ══════════
    def _build_leaderboard(self):
        scroll, content, layout = self._scroll_page()
        self.pages["leaderboard"] = scroll
        self.lb_layout = layout
        
    def _refresh_leaderboard(self):
        while self.lb_layout.count():
            item = self.lb_layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
            
        t = QLabel("🏆  Top Performers"); t.setFont(QFont("Segoe UI",20,QFont.Bold)); t.setStyleSheet("color:#f0f0f5;")
        sub = QLabel("Global ranking across all loaded profiles"); sub.setStyleSheet("color:#8a8ea8;font-size:13px;")
        self.lb_layout.addWidget(t); self.lb_layout.addWidget(sub); self.lb_layout.addSpacing(10)
        
        if not self.leaderboard:
            self.lb_layout.addWidget(QLabel("No records yet. Be the first to take a quiz!")); 
            self.lb_layout.addStretch(); return
            
        table = QTableWidget(len(self.leaderboard),5)
        table.setHorizontalHeaderLabels(["Rank","Player","Score","Accuracy","Date"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.setStyleSheet(TABLE_CSS); table.verticalHeader().setVisible(False)
        table.setEditTriggers(QTableWidget.NoEditTriggers); table.setMaximumHeight(35 + (38*len(self.leaderboard)))
        
        for i, (player, score, maxx, pct, dt) in enumerate(self.leaderboard):
            rank_item = QTableWidgetItem(f"#{i+1}")
            if i==0: rank_item.setForeground(QColor("#fdcb6e"))  # Gold
            elif i==1: rank_item.setForeground(QColor("#dfe6e9"))  # Silver
            elif i==2: rank_item.setForeground(QColor("#cd6133"))  # Bronze
            for j, val in enumerate([rank_item, QTableWidgetItem(player), QTableWidgetItem(f"{score:.1f}/{maxx:.0f}"), QTableWidgetItem(f"{pct}%"), QTableWidgetItem(dt)]):
                if isinstance(val, str): val = QTableWidgetItem(val)
                table.setItem(i, j, val)
        self.lb_layout.addWidget(table)
        self.lb_layout.addStretch()

    # ══════════ SETTINGS ══════════
    def _build_settings(self):
        scroll, content, layout = self._scroll_page()
        self.pages["settings"] = scroll
        t = QLabel("⚙️  Settings"); t.setFont(QFont("Segoe UI",20,QFont.Bold)); t.setStyleSheet("color:#f0f0f5;")
        layout.addWidget(t)
        # Name Config
        nf = QFrame(); nf.setStyleSheet("QFrame{background:#1e2235;border:1px solid #2a2f45;border-radius:12px;padding:16px;}")
        nl = QVBoxLayout(nf)
        nl.addWidget(QLabel("👤  Change Display Name")); nl.itemAt(0).widget().setStyleSheet("color:#f0f0f5;font-size:14px;font-weight:bold;border:none;")
        self.settings_name = QLineEdit(); self.settings_name.setStyleSheet(INPUT_CSS)
        self.settings_name.setText(self.player)
        nl.addWidget(self.settings_name)
        save = QPushButton("Save Details"); save.setStyleSheet(BTN_PRIMARY); save.setCursor(Qt.PointingHandCursor)
        save.clicked.connect(self._save_settings)
        nl.addWidget(save); layout.addWidget(nf); layout.addStretch()

    def _save_settings(self):
        n=self.settings_name.text().strip()
        if not n: QMessageBox.warning(self,"Required","Name cannot be empty."); return
        self.player=n; self.user_label.setText(f"  👤 {n}")
        QMessageBox.information(self,"Saved",f"Name changed to: {n}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    palette = QPalette()
    palette.setColor(QPalette.Window, QColor("#0f1117"))
    palette.setColor(QPalette.WindowText, QColor("#f0f0f5"))
    app.setPalette(palette)
    window = QuizApp()
    window.show()
    sys.exit(app.exec_())
