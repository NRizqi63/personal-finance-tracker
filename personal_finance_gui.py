import json
import os
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime

try:
    import customtkinter as ctk
except ImportError:
    raise SystemExit(
        "CustomTkinter belum terpasang.\n"
        "Jalankan: py -m pip install customtkinter"
    )

# =========================================================
# KONFIGURASI
# =========================================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(APP_DIR, "finance_data.json")

BG = "#111827"
SIDEBAR = "#172033"
PANEL = "#1B2638"
PANEL_LIGHT = "#27364B"
TEXT = "#F4F6FB"
MUTED = "#AAB6C8"
BLUE = "#7C9CF5"
PURPLE = "#B19AF7"
RED = "#F08C91"
BORDER = "#2D3B50"
FONT = "Segoe UI"
CATEGORY_OPTIONS = [
    "Makanan", "Transportasi", "Belanja", "Tagihan", "Kesehatan",
    "Hiburan", "Pendidikan", "Gaji", "Bonus", "Investasi", "Lainnya"
]
PAYMENT_OPTIONS = [
    "Cash", "Transfer Bank", "QRIS", "E-Wallet", "Debit", "Kartu Kredit"
]


# =========================================================
# DATA DAN PENYIMPANAN
# =========================================================

def load_data():
    """Membaca transaksi dan budget dari file JSON."""
    if not os.path.exists(DATA_FILE):
        return {"transactions": [], "budgets": {}}

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Format data tidak sesuai.")

        data.setdefault("transactions", [])
        data.setdefault("budgets", {})
        return data

    except (json.JSONDecodeError, OSError, ValueError):
        messagebox.showwarning(
            "Data tidak terbaca",
            "File finance_data.json tidak bisa dibaca. "
            "Aplikasi akan dimulai dengan data kosong."
        )
        return {"transactions": [], "budgets": {}}


def save_data():
    """Menyimpan seluruh data aplikasi ke JSON."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(app_data, file, indent=4, ensure_ascii=False)
    except OSError as error:
        messagebox.showerror("Gagal menyimpan", str(error))


app_data = load_data()
transactions = app_data["transactions"]
budgets = app_data["budgets"]


def next_transaction_id():
    """Membuat ID baru yang tidak bentrok setelah transaksi dihapus."""
    if not transactions:
        return 1
    return max(int(item.get("id", 0)) for item in transactions) + 1


def rupiah(value):
    return "Rp" + f"{int(value):,}".replace(",", ".")


# =========================================================
# APLIKASI GUI
# =========================================================

class FinanceApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Personal Finance Tracker")
        self.geometry("1280x820")
        self.minsize(1080, 700)
        self.configure(fg_color=BG)

        self.current_page = "Dashboard"
        self.selected_transaction_id = None

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_main_area()
        self.show_dashboard()

    # -----------------------------------------------------
    # LAYOUT UTAMA
    # -----------------------------------------------------

    def create_sidebar(self):
        self.sidebar = ctk.CTkFrame(
            self, width=220, corner_radius=0, fg_color=SIDEBAR
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="FINANCE",
            font=ctk.CTkFont(family=FONT, size=25, weight="bold"),
            text_color=TEXT
        ).pack(anchor="w", padx=24, pady=(30, 4))

        ctk.CTkLabel(
            self.sidebar,
            text="PERSONAL TRACKER",
            font=ctk.CTkFont(family=FONT, size=10, weight="bold"),
            text_color=MUTED
        ).pack(anchor="w", padx=25, pady=(0, 35))

        self.nav_buttons = {}
        pages = [
            ("Dashboard", "▦  Dashboard"),
            ("Transaksi", "⇄  Transaksi"),
            ("Budget", "◷  Budget"),
        ]

        for page, label in pages:
            button = ctk.CTkButton(
                self.sidebar,
                text=label,
                anchor="w",
                height=44,
                corner_radius=10,
                fg_color="transparent",
                hover_color=PANEL_LIGHT,
                text_color=TEXT,
                font=ctk.CTkFont(family=FONT, size=14),
                command=lambda p=page: self.navigate(p)
            )
            button.pack(fill="x", padx=14, pady=4)
            self.nav_buttons[page] = button

        ctk.CTkLabel(
            self.sidebar,
            text="PERSONAL FINANCE\nVersion 1.0",
            justify="left",
            text_color=MUTED,
            font=ctk.CTkFont(size=11)
        ).pack(side="bottom", anchor="w", padx=22, pady=24)

    def create_main_area(self):
        self.main = ctk.CTkFrame(self, fg_color=BG, corner_radius=0)
        self.main.grid(row=0, column=1, sticky="nsew", padx=28, pady=24)
        self.main.grid_columnconfigure(0, weight=1)
        self.main.grid_rowconfigure(1, weight=1)

        self.header = ctk.CTkFrame(self.main, fg_color="transparent")
        self.header.grid(row=0, column=0, sticky="ew", pady=(0, 22))
        self.header.grid_columnconfigure(0, weight=1)

        self.page_title = ctk.CTkLabel(
            self.header,
            text="Dashboard",
            font=ctk.CTkFont(family=FONT, size=29, weight="bold"),
            text_color=TEXT
        )
        self.page_title.grid(row=0, column=0, sticky="w")

        self.page_subtitle = ctk.CTkLabel(
            self.header,
            text="Ringkasan kondisi keuanganmu.",
            font=ctk.CTkFont(family=FONT, size=13),
            text_color=MUTED
        )
        self.page_subtitle.grid(row=1, column=0, sticky="w", pady=(4, 0))

        self.content = ctk.CTkFrame(self.main, fg_color="transparent")
        self.content.grid(row=1, column=0, sticky="nsew")
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(0, weight=1)

    def navigate(self, page):
        if page == "Dashboard":
            self.show_dashboard()
        elif page == "Transaksi":
            self.show_transactions()
        elif page == "Budget":
            self.show_budget()

    def set_page_header(self, title, subtitle):
        self.page_title.configure(text=title)
        self.page_subtitle.configure(text=subtitle)

        for page, button in self.nav_buttons.items():
            button.configure(
                fg_color=PANEL_LIGHT if page == title else "transparent"
            )

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def make_card(self, parent, title, value, accent):
        card = ctk.CTkFrame(
            parent, fg_color=PANEL, corner_radius=14,
            border_width=1, border_color=BORDER
        )
        ctk.CTkLabel(
            card, text=title, text_color=MUTED,
            font=ctk.CTkFont(family=FONT, size=13)
        ).pack(anchor="w", padx=18, pady=(17, 8))

        ctk.CTkLabel(
            card, text=value, text_color=accent,
            font=ctk.CTkFont(family=FONT, size=24, weight="bold")
        ).pack(anchor="w", padx=18, pady=(0, 17))
        return card

    # -----------------------------------------------------
    # PERHITUNGAN
    # -----------------------------------------------------

    def calculate_totals(self):
        income = sum(
            int(t["amount"]) for t in transactions
            if t.get("type") == "income"
        )
        expense = sum(
            int(t["amount"]) for t in transactions
            if t.get("type") == "expense"
        )
        return income, expense, income - expense

    # -----------------------------------------------------
    # DASHBOARD
    # -----------------------------------------------------

    def show_dashboard(self):
        self.current_page = "Dashboard"
        self.set_page_header(
            "Dashboard", "Ringkasan kondisi keuanganmu."
        )
        self.clear_content()

        income, expense, balance = self.calculate_totals()

        cards = ctk.CTkFrame(self.content, fg_color="transparent")
        cards.grid(row=0, column=0, sticky="ew")
        for column in range(3):
            cards.grid_columnconfigure(column, weight=1)

        self.make_card(
            cards, "TOTAL SALDO", rupiah(balance), BLUE
        ).grid(row=0, column=0, sticky="ew", padx=(0, 8))

        self.make_card(
            cards, "TOTAL PEMASUKAN", rupiah(income), PURPLE
        ).grid(row=0, column=1, sticky="ew", padx=8)

        self.make_card(
            cards, "TOTAL PENGELUARAN", rupiah(expense), RED
        ).grid(row=0, column=2, sticky="ew", padx=(8, 0))

        lower = ctk.CTkFrame(self.content, fg_color="transparent")
        lower.grid(row=1, column=0, sticky="nsew", pady=(20, 0))
        lower.grid_columnconfigure(0, weight=3)
        lower.grid_columnconfigure(1, weight=2)
        lower.grid_rowconfigure(0, weight=1)
        self.content.grid_rowconfigure(1, weight=1)

        recent = ctk.CTkFrame(
            lower, fg_color=PANEL, corner_radius=14,
            border_width=1, border_color=BORDER
        )
        recent.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        ctk.CTkLabel(
            recent, text="Transaksi Terbaru",
            font=ctk.CTkFont(family=FONT, size=18, weight="bold"),
            text_color=TEXT
        ).pack(anchor="w", padx=18, pady=(18, 12))

        latest = sorted(
            transactions,
            key=lambda t: t.get("date", ""),
            reverse=True
        )[:6]

        if not latest:
            ctk.CTkLabel(
                recent, text="Belum ada transaksi.\nTambahkan transaksi pertamamu.",
                text_color=MUTED, justify="left"
            ).pack(anchor="w", padx=18, pady=12)
        else:
            for item in latest:
                row = ctk.CTkFrame(recent, fg_color="transparent")
                row.pack(fill="x", padx=18, pady=6)
                row.grid_columnconfigure(0, weight=1)

                ctk.CTkLabel(
                    row,
                    text=f"{item.get('nama', '-')}\n{item.get('category', '-')}",
                    justify="left", text_color=TEXT
                ).grid(row=0, column=0, sticky="w")

                color = PURPLE if item.get("type") == "income" else RED
                prefix = "+" if item.get("type") == "income" else "-"
                ctk.CTkLabel(
                    row,
                    text=prefix + rupiah(item.get("amount", 0)),
                    text_color=color,
                    font=ctk.CTkFont(weight="bold")
                ).grid(row=0, column=1, sticky="e")

        quick = ctk.CTkFrame(
            lower, fg_color=PANEL, corner_radius=14,
            border_width=1, border_color=BORDER
        )
        quick.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        ctk.CTkLabel(
            quick, text="Aksi Cepat",
            font=ctk.CTkFont(family=FONT, size=18, weight="bold"),
            text_color=TEXT
        ).pack(anchor="w", padx=18, pady=(18, 16))

        ctk.CTkButton(
            quick, text="+ Tambah Pemasukan", height=42,
            fg_color=PURPLE, hover_color="#8063D8",
            command=lambda: self.open_transaction_form("income")
        ).pack(fill="x", padx=18, pady=7)

        ctk.CTkButton(
            quick, text="− Tambah Pengeluaran", height=42,
            fg_color=RED, hover_color="#C75F6B",
            command=lambda: self.open_transaction_form("expense")
        ).pack(fill="x", padx=18, pady=7)

        ctk.CTkButton(
            quick, text="Lihat Semua Transaksi", height=42,
            fg_color=PANEL_LIGHT, hover_color="#35415B",
            command=self.show_transactions
        ).pack(fill="x", padx=18, pady=7)

    # -----------------------------------------------------
    # TRANSAKSI
    # -----------------------------------------------------

    def show_transactions(self):
        self.current_page = "Transaksi"
        self.set_page_header(
            "Transaksi", "Kelola pemasukan dan pengeluaran."
        )
        self.clear_content()

        toolbar = ctk.CTkFrame(self.content, fg_color="transparent")
        toolbar.grid(row=0, column=0, sticky="ew", pady=(0, 12))

        ctk.CTkButton(
            toolbar, text="+ Pemasukan", fg_color=PURPLE,
            hover_color="#8063D8",
            command=lambda: self.open_transaction_form("income")
        ).pack(side="left", padx=(0, 8))

        ctk.CTkButton(
            toolbar, text="− Pengeluaran", fg_color=RED,
            hover_color="#C75F6B",
            command=lambda: self.open_transaction_form("expense")
        ).pack(side="left", padx=8)

        ctk.CTkButton(
            toolbar, text="Edit", fg_color=PANEL_LIGHT,
            command=self.edit_selected_transaction
        ).pack(side="right", padx=(8, 0))

        ctk.CTkButton(
            toolbar, text="Hapus", fg_color="#743B48",
            hover_color="#914A59",
            command=self.delete_selected_transaction
        ).pack(side="right", padx=8)

        filter_frame = ctk.CTkFrame(
            self.content, fg_color=PANEL, corner_radius=12
        )
        filter_frame.grid(row=1, column=0, sticky="ew", pady=(0, 12))

        self.filter_type = ctk.StringVar(value="Semua")
        self.filter_category = ctk.StringVar(value="Semua")
        self.search_text = ctk.StringVar(value="")

        ctk.CTkLabel(
            filter_frame, text="Jenis:", text_color=MUTED
        ).pack(side="left", padx=(14, 5), pady=12)

        type_menu = ctk.CTkOptionMenu(
            filter_frame, variable=self.filter_type,
            values=["Semua", "income", "expense"],
            width=120, command=lambda _: self.refresh_transaction_table()
        )
        type_menu.pack(side="left", padx=5)

        ctk.CTkLabel(
            filter_frame, text="Kategori:", text_color=MUTED
        ).pack(side="left", padx=(12, 5))

        categories = sorted({
            str(t.get("category", "")) for t in transactions
            if t.get("category")
        })
        category_menu = ctk.CTkOptionMenu(
            filter_frame, variable=self.filter_category,
            values=["Semua"] + categories,
            width=140, command=lambda _: self.refresh_transaction_table()
        )
        category_menu.pack(side="left", padx=5)

        search = ctk.CTkEntry(
            filter_frame, textvariable=self.search_text,
            placeholder_text="Cari nama transaksi...",
            width=190
        )
        search.pack(side="right", padx=14, pady=10)
        search.bind("<KeyRelease>", lambda _: self.refresh_transaction_table())

        # Daftar transaksi berbentuk kartu agar lebih lega dan mudah dibaca.
        self.transaction_list = ctk.CTkScrollableFrame(
            self.content, fg_color="transparent",
            corner_radius=16,
            scrollbar_button_color=PANEL_LIGHT,
            scrollbar_button_hover_color=BLUE
        )
        self.transaction_list.grid(row=2, column=0, sticky="nsew")
        self.content.grid_rowconfigure(2, weight=1)

        self.refresh_transaction_table()

    def get_filtered_transactions(self):
        result = []
        selected_type = self.filter_type.get()
        selected_category = self.filter_category.get()
        keyword = self.search_text.get().strip().lower()

        for item in transactions:
            if selected_type != "Semua" and item.get("type") != selected_type:
                continue
            if (
                selected_category != "Semua"
                and item.get("category", "").lower() != selected_category.lower()
            ):
                continue
            if keyword and keyword not in item.get("nama", "").lower():
                continue
            result.append(item)

        return sorted(result, key=lambda t: int(t.get("id", 0)), reverse=True)

    def refresh_transaction_table(self):
        if not hasattr(self, "transaction_list") or not self.transaction_list.winfo_exists():
            return

        for widget in self.transaction_list.winfo_children():
            widget.destroy()

        items = self.get_filtered_transactions()
        if not items:
            empty = ctk.CTkFrame(
                self.transaction_list, fg_color=PANEL, corner_radius=18,
                border_width=1, border_color=BORDER
            )
            empty.pack(fill="x", padx=4, pady=8)
            ctk.CTkLabel(
                empty, text="Belum ada transaksi yang cocok",
                font=ctk.CTkFont(family=FONT, size=16, weight="bold"),
                text_color=TEXT
            ).pack(anchor="w", padx=22, pady=(20, 5))
            ctk.CTkLabel(
                empty, text="Coba ubah filter atau tambahkan transaksi baru.",
                font=ctk.CTkFont(family=FONT, size=13), text_color=MUTED
            ).pack(anchor="w", padx=22, pady=(0, 20))
            return

        for item in items:
            selected = self.selected_transaction_id == int(item.get("id", 0))
            is_income = item.get("type") == "income"
            accent = PURPLE if is_income else RED
            sign = "+" if is_income else "−"
            kind = "Pemasukan" if is_income else "Pengeluaran"

            card = ctk.CTkFrame(
                self.transaction_list, fg_color=PANEL_LIGHT if selected else PANEL,
                corner_radius=16, border_width=2 if selected else 1,
                border_color=BLUE if selected else BORDER
            )
            card.pack(fill="x", padx=4, pady=6)
            card.grid_columnconfigure(0, weight=1)

            info = ctk.CTkFrame(card, fg_color="transparent")
            info.grid(row=0, column=0, sticky="ew", padx=18, pady=15)
            info.grid_columnconfigure(0, weight=1)

            ctk.CTkLabel(
                info, text=item.get("nama", "Transaksi tanpa nama"),
                font=ctk.CTkFont(family=FONT, size=16, weight="bold"),
                text_color=TEXT, anchor="w"
            ).grid(row=0, column=0, sticky="w")

            ctk.CTkLabel(
                info, text=f"{item.get('category', 'Lainnya')}   ·   {item.get('date', '-')}",
                font=ctk.CTkFont(family=FONT, size=12),
                text_color=MUTED, anchor="w"
            ).grid(row=1, column=0, sticky="w", pady=(5, 0))

            ctk.CTkLabel(
                info, text=f"{kind}  ·  {item.get('payment', '-')}",
                font=ctk.CTkFont(family=FONT, size=12),
                text_color=accent, anchor="w"
            ).grid(row=2, column=0, sticky="w", pady=(5, 0))

            right = ctk.CTkFrame(card, fg_color="transparent")
            right.grid(row=0, column=1, sticky="e", padx=18, pady=12)
            ctk.CTkLabel(
                right, text=sign + rupiah(item.get("amount", 0)),
                font=ctk.CTkFont(family=FONT, size=17, weight="bold"),
                text_color=accent
            ).pack(anchor="e", pady=(0, 8))
            ctk.CTkButton(
                right, text="Terpilih" if selected else "Pilih",
                width=88, height=30, corner_radius=9,
                fg_color=BLUE if selected else PANEL_LIGHT,
                hover_color="#607FD6",
                font=ctk.CTkFont(family=FONT, size=12),
                command=lambda tid=int(item.get("id", 0)): self.select_transaction(tid)
            ).pack(anchor="e")

    def select_transaction(self, transaction_id):
        self.selected_transaction_id = transaction_id
        self.refresh_transaction_table()

    def open_transaction_form(self, transaction_type, existing=None):
        is_edit = existing is not None
        title = "Edit Transaksi" if is_edit else (
            "Tambah Pemasukan" if transaction_type == "income"
            else "Tambah Pengeluaran"
        )

        dialog = ctk.CTkToplevel(self)
        dialog.title(title)
        dialog.geometry("470x610")
        dialog.resizable(False, False)
        dialog.configure(fg_color=BG)
        dialog.transient(self)
        dialog.grab_set()

        ctk.CTkLabel(
            dialog, text=title,
            font=ctk.CTkFont(family=FONT, size=23, weight="bold"),
            text_color=TEXT
        ).pack(anchor="w", padx=25, pady=(24, 18))

        fields = {}

        def add_field(label, key, placeholder="", default="", options=None):
            ctk.CTkLabel(
                dialog, text=label, text_color=MUTED,
                font=ctk.CTkFont(family=FONT, size=13, weight="bold")
            ).pack(anchor="w", padx=25, pady=(10, 5))

            if options is not None:
                values = list(options)
                if default and str(default) not in values:
                    values.insert(0, str(default))
                widget = ctk.CTkOptionMenu(
                    dialog, values=values, height=42,
                    fg_color=PANEL_LIGHT, button_color=BLUE,
                    button_hover_color="#607FD6",
                    dropdown_fg_color=PANEL, text_color=TEXT,
                    font=ctk.CTkFont(family=FONT, size=13),
                    dropdown_font=ctk.CTkFont(family=FONT, size=13)
                )
                widget.set(str(default) if default else values[0])
            else:
                widget = ctk.CTkEntry(
                    dialog, height=42, placeholder_text=placeholder,
                    font=ctk.CTkFont(family=FONT, size=13)
                )
                if default != "":
                    widget.insert(0, str(default))
            widget.pack(fill="x", padx=25)
            fields[key] = widget

        add_field(
            "Nama transaksi", "nama", "Contoh: Makan siang",
            existing.get("nama", "") if is_edit else ""
        )
        existing_category = existing.get("category", "") if is_edit else ""
        category_values = list(CATEGORY_OPTIONS)
        category_values.extend(
            c for c in sorted({str(t.get("category", "")) for t in transactions if t.get("category")})
            if c not in category_values
        )
        add_field(
            "Kategori", "category", default=existing_category,
            options=category_values
        )
        add_field(
            "Nominal (angka saja)", "amount", "Contoh: 25000",
            existing.get("amount", "") if is_edit else ""
        )
        add_field(
            "Metode pembayaran", "payment",
            default=existing.get("payment", "") if is_edit else "",
            options=PAYMENT_OPTIONS
        )

        def save_transaction():
            name = fields["nama"].get().strip()
            category = fields["category"].get().strip()
            amount_text = fields["amount"].get().strip()
            payment = fields["payment"].get().strip()

            if not all([name, category, amount_text, payment]):
                messagebox.showwarning(
                    "Data belum lengkap",
                    "Semua kolom wajib diisi.",
                    parent=dialog
                )
                return

            try:
                amount = int(amount_text)
                if amount <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showwarning(
                    "Nominal tidak valid",
                    "Nominal harus berupa angka lebih dari 0.",
                    parent=dialog
                )
                return

            if is_edit:
                existing.update({
                    "nama": name,
                    "category": category,
                    "amount": amount,
                    "payment": payment
                })
            else:
                transactions.append({
                    "id": next_transaction_id(),
                    "nama": name,
                    "type": transaction_type,
                    "category": category,
                    "amount": amount,
                    "payment": payment,
                    "date": datetime.now().strftime("%Y-%m-%d")
                })

            save_data()
            dialog.destroy()
            self.refresh_current_page()

        ctk.CTkButton(
            dialog, text="Simpan Transaksi",
            height=42, fg_color=BLUE,
            hover_color="#4D6ED4",
            command=save_transaction
        ).pack(fill="x", padx=25, pady=25)

    def get_selected_transaction(self):
        if self.selected_transaction_id is None:
            messagebox.showinfo(
                "Pilih transaksi", "Klik tombol 'Pilih' pada salah satu kartu transaksi terlebih dahulu."
            )
            return None

        for item in transactions:
            if int(item.get("id", 0)) == int(self.selected_transaction_id):
                return item
        self.selected_transaction_id = None
        return None

    def edit_selected_transaction(self):
        item = self.get_selected_transaction()
        if item:
            self.open_transaction_form(item.get("type", "expense"), item)

    def delete_selected_transaction(self):
        item = self.get_selected_transaction()
        if not item:
            return

        confirm = messagebox.askyesno(
            "Konfirmasi hapus",
            f"Yakin ingin menghapus transaksi '{item.get('nama', '-')}'?"
        )
        if confirm:
            transactions.remove(item)
            self.selected_transaction_id = None
            save_data()
            self.refresh_current_page()

    # -----------------------------------------------------
    # BUDGET
    # -----------------------------------------------------

    def show_budget(self):
        self.current_page = "Budget"
        self.set_page_header(
            "Budget", "Atur batas pengeluaran untuk setiap kategori."
        )
        self.clear_content()

        top = ctk.CTkFrame(self.content, fg_color="transparent")
        top.grid(row=0, column=0, sticky="ew", pady=(0, 15))

        ctk.CTkButton(
            top, text="+ Atur Budget", fg_color=BLUE,
            hover_color="#4D6ED4",
            command=self.open_budget_form
        ).pack(side="left")

        if not budgets:
            empty = ctk.CTkFrame(
                self.content, fg_color=PANEL, corner_radius=14
            )
            empty.grid(row=1, column=0, sticky="nsew")
            ctk.CTkLabel(
                empty,
                text="Belum ada budget.\nKlik 'Atur Budget' untuk membuat anggaran pertama.",
                text_color=MUTED, justify="center",
                font=ctk.CTkFont(size=14)
            ).pack(expand=True, pady=60)
            self.content.grid_rowconfigure(1, weight=1)
            return

        scroll = ctk.CTkScrollableFrame(
            self.content, fg_color="transparent"
        )
        scroll.grid(row=1, column=0, sticky="nsew")
        self.content.grid_rowconfigure(1, weight=1)

        for category, budget in budgets.items():
            spent = sum(
                int(t.get("amount", 0))
                for t in transactions
                if t.get("type") == "expense"
                and t.get("category", "").lower() == category.lower()
            )
            remaining = int(budget) - spent
            progress = min(spent / int(budget), 1.0) if int(budget) > 0 else 0

            card = ctk.CTkFrame(
                scroll, fg_color=PANEL, corner_radius=14,
                border_width=1, border_color=BORDER
            )
            card.pack(fill="x", pady=7, padx=2)

            header = ctk.CTkFrame(card, fg_color="transparent")
            header.pack(fill="x", padx=18, pady=(15, 4))

            ctk.CTkLabel(
                header, text=category,
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=TEXT
            ).pack(side="left")

            ctk.CTkButton(
                header, text="Ubah", width=65, height=28,
                fg_color=PANEL_LIGHT,
                command=lambda c=category, b=budget: self.open_budget_form(c, b)
            ).pack(side="right")

            ctk.CTkLabel(
                card,
                text=f"{rupiah(spent)} terpakai dari {rupiah(budget)}",
                text_color=MUTED
            ).pack(anchor="w", padx=18, pady=(5, 8))

            progress_bar = ctk.CTkProgressBar(
                card, progress_color=RED if spent > int(budget) else BLUE,
                fg_color=PANEL_LIGHT, height=10
            )
            progress_bar.pack(fill="x", padx=18, pady=4)
            progress_bar.set(progress)

            if remaining < 0:
                status = f"Melebihi budget sebesar {rupiah(abs(remaining))}"
                status_color = RED
            elif remaining == 0:
                status = "Budget sudah habis"
                status_color = RED
            else:
                status = f"Sisa budget: {rupiah(remaining)}"
                status_color = PURPLE

            ctk.CTkLabel(
                card, text=status, text_color=status_color
            ).pack(anchor="w", padx=18, pady=(5, 15))

    def open_budget_form(self, existing_category=None, existing_amount=None):
        dialog = ctk.CTkToplevel(self)
        dialog.title("Atur Budget")
        dialog.geometry("390x300")
        dialog.resizable(False, False)
        dialog.configure(fg_color=BG)
        dialog.transient(self)
        dialog.grab_set()

        ctk.CTkLabel(
            dialog, text="Atur Budget Kategori",
            font=ctk.CTkFont(family=FONT, size=22, weight="bold"),
            text_color=TEXT
        ).pack(anchor="w", padx=24, pady=(24, 18))

        ctk.CTkLabel(
            dialog, text="Nama kategori", text_color=MUTED
        ).pack(anchor="w", padx=24, pady=(5, 4))

        category_entry = ctk.CTkEntry(
            dialog, height=38, placeholder_text="Contoh: Makanan"
        )
        category_entry.pack(fill="x", padx=24)
        if existing_category:
            category_entry.insert(0, existing_category)

        ctk.CTkLabel(
            dialog, text="Batas budget (angka saja)", text_color=MUTED
        ).pack(anchor="w", padx=24, pady=(12, 4))

        amount_entry = ctk.CTkEntry(
            dialog, height=38, placeholder_text="Contoh: 1000000"
        )
        amount_entry.pack(fill="x", padx=24)
        if existing_amount is not None:
            amount_entry.insert(0, str(existing_amount))

        def save_budget():
            category = category_entry.get().strip().title()
            amount_text = amount_entry.get().strip()

            if not category or not amount_text:
                messagebox.showwarning(
                    "Data belum lengkap", "Isi kategori dan nominal budget.",
                    parent=dialog
                )
                return

            try:
                amount = int(amount_text)
                if amount <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showwarning(
                    "Nominal tidak valid",
                    "Budget harus berupa angka lebih dari 0.",
                    parent=dialog
                )
                return

            budgets[category] = amount
            save_data()
            dialog.destroy()
            self.show_budget()

        ctk.CTkButton(
            dialog, text="Simpan Budget", height=40,
            fg_color=BLUE, command=save_budget
        ).pack(fill="x", padx=24, pady=22)

    # -----------------------------------------------------
    # REFRESH
    # -----------------------------------------------------

    def refresh_current_page(self):
        if self.current_page == "Dashboard":
            self.show_dashboard()
        elif self.current_page == "Transaksi":
            self.show_transactions()
        elif self.current_page == "Budget":
            self.show_budget()


if __name__ == "__main__":
    app = FinanceApp()
    app.mainloop()
