import csv
import re
import customtkinter as ctk
from tkinter import filedialog, messagebox


CSV_HEADERS = [
    "item",
    "seller",
    "stock",
    "price",
    "piece_type",
    "short_description",
]


def parse_stock(stock_string):
    """
    Parse stock strings like:
    G1:120; G2:110; G3:85
    """
    stock_dict = {}

    if not stock_string:
        return stock_dict

    for part in stock_string.split(";"):
        part = part.strip()

        if not part or ":" not in part:
            continue

        day_key, value = part.split(":", 1)
        day_key = day_key.strip()
        value = value.strip()

        if re.fullmatch(r"G\d+", day_key):
            stock_dict[day_key] = value

    return stock_dict


def serialize_stock(stock_dict):
    """
    Rebuild stock dictionary into:
    G1:120; G2:110; G3:85
    """
    def day_sort_key(day_key):
        match = re.fullmatch(r"G(\d+)", day_key)
        if match:
            return int(match.group(1))
        return 999999

    return "; ".join(
        f"{day_key}:{stock_dict[day_key]}"
        for day_key in sorted(stock_dict.keys(), key=day_sort_key)
    )


def get_day_stock_from_dict(stock_dict, day):
    return stock_dict.get(f"G{day}", "not listed")


def apply_price_modifier(price, modifier):
    try:
        base_price = float(price)
    except (TypeError, ValueError):
        return price

    try:
        percentage = float(modifier)
    except (TypeError, ValueError):
        percentage = 0

    return round(base_price * (1 + percentage / 100), 2)


class MarketStockApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("DnD / Pathfinder Market Stock Manager")
        self.geometry("1150x750")
        self.minsize(950, 600)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.csv_path = None
        self.rows = []
        self.fieldnames = CSV_HEADERS[:]

        self.current_day = 1
        self.selected_seller = "All sellers"
        self.show_out_of_stock = True

        # Real cache:
        # one cached object per CSV row, including parsed stock and persistent widgets.
        self.cached_items = []
        self.visible_cached_items = []
        self.all_sellers = ["All sellers"]

        self.protocol("WM_DELETE_WINDOW", self.on_close)

        self.create_layout()

    def create_layout(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.top_bar = ctk.CTkFrame(self, corner_radius=0)
        self.top_bar.grid(row=0, column=0, sticky="ew", padx=0, pady=0)

        for col in range(10):
            self.top_bar.grid_columnconfigure(col, weight=0)

        self.top_bar.grid_columnconfigure(1, weight=1)

        self.load_button = ctk.CTkButton(
            self.top_bar,
            text="Load CSV",
            command=self.load_csv,
            width=110,
        )
        self.load_button.grid(row=0, column=0, padx=10, pady=10)

        self.path_label = ctk.CTkLabel(
            self.top_bar,
            text="No CSV loaded",
            anchor="w",
        )
        self.path_label.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

        self.previous_button = ctk.CTkButton(
            self.top_bar,
            text="Previous Day",
            command=self.previous_day,
            width=120,
        )
        self.previous_button.grid(row=0, column=2, padx=5, pady=10)

        self.day_label = ctk.CTkLabel(
            self.top_bar,
            text="Day 1",
            width=80,
            font=ctk.CTkFont(size=16, weight="bold"),
        )
        self.day_label.grid(row=0, column=3, padx=5, pady=10)

        self.next_button = ctk.CTkButton(
            self.top_bar,
            text="Next Day",
            command=self.next_day,
            width=120,
        )
        self.next_button.grid(row=0, column=4, padx=5, pady=10)

        self.seller_dropdown = ctk.CTkOptionMenu(
            self.top_bar,
            values=["All sellers"],
            command=self.on_seller_change,
            width=170,
        )
        self.seller_dropdown.grid(row=0, column=5, padx=10, pady=10)

        self.stock_toggle = ctk.CTkSwitch(
            self.top_bar,
            text="Show out of stock",
            command=self.on_stock_toggle,
        )
        self.stock_toggle.select()
        self.stock_toggle.grid(row=0, column=6, padx=10, pady=10)

        self.price_modifier_label = ctk.CTkLabel(
            self.top_bar,
            text="Price %:",
        )
        self.price_modifier_label.grid(row=0, column=7, padx=(10, 2), pady=10)

        self.price_modifier_entry = ctk.CTkEntry(
            self.top_bar,
            placeholder_text="+20 / -10",
            width=90,
        )
        self.price_modifier_entry.grid(row=0, column=8, padx=(2, 10), pady=10)
        self.price_modifier_entry.bind("<KeyRelease>", lambda event: self.update_visible_price_labels())

        self.main_scroll = ctk.CTkScrollableFrame(self)
        self.main_scroll.grid(row=1, column=0, sticky="nsew", padx=12, pady=(12, 6))
        self.main_scroll.grid_columnconfigure(0, weight=1)

        self.bottom_bar = ctk.CTkFrame(self, corner_radius=0)
        self.bottom_bar.grid(row=2, column=0, sticky="ew", padx=0, pady=0)
        self.bottom_bar.grid_columnconfigure(0, weight=1)

        self.status_label = ctk.CTkLabel(
            self.bottom_bar,
            text="",
            anchor="w",
        )
        self.status_label.grid(row=0, column=0, sticky="ew", padx=12, pady=10)

        self.apply_button = ctk.CTkButton(
            self.bottom_bar,
            text="Apply",
            command=self.apply_visible_stock_edits,
            width=130,
        )
        self.apply_button.grid(row=0, column=1, sticky="e", padx=12, pady=10)

        self.empty_label = ctk.CTkLabel(
            self.main_scroll,
            text="Load a CSV file to begin.",
            font=ctk.CTkFont(size=18),
        )
        self.empty_label.grid(row=0, column=0, padx=20, pady=40)

    def load_csv(self):
        path = filedialog.askopenfilename(
            title="Select market CSV",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
        )

        if not path:
            return

        try:
            with open(path, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                if not reader.fieldnames:
                    messagebox.showwarning("Invalid CSV", "The selected CSV has no headers.")
                    return

                missing_headers = [
                    header for header in CSV_HEADERS
                    if header not in reader.fieldnames
                ]

                if missing_headers:
                    messagebox.showwarning(
                        "Invalid CSV",
                        "Missing required headers:\n" + ", ".join(missing_headers),
                    )
                    return

                self.fieldnames = reader.fieldnames
                self.rows = []

                for row in reader:
                    cleaned_row = {}

                    for field in self.fieldnames:
                        cleaned_row[field] = row.get(field, "")

                    self.rows.append(cleaned_row)

            self.csv_path = path
            self.path_label.configure(text=path)
            self.current_day = 1
            self.selected_seller = "All sellers"

            self.clear_existing_cards()
            self.build_full_cache_after_csv_load()
            self.update_seller_dropdown()
            self.update_day_label()
            self.refresh_visible_cards()

        except Exception as error:
            messagebox.showerror("Load Error", f"Could not load CSV:\n{error}")

    def clear_existing_cards(self):
        for widget in self.main_scroll.winfo_children():
            widget.destroy()

        self.cached_items = []
        self.visible_cached_items = []

    def build_full_cache_after_csv_load(self):
        """
        This is the expensive phase, intentionally done once right after CSV load.

        It pre-parses stock values and creates every item card once.
        After this, changing day/seller/toggle does not rebuild the UI.
        It only hides/shows existing cards and updates stock labels.
        """
        sellers = set()

        for row_index, row in enumerate(self.rows):
            seller = row.get("seller", "").strip() or "Unknown seller"
            sellers.add(seller)

            stock_by_day = parse_stock(row.get("stock", ""))

            cached_item = {
                "row_index": row_index,
                "row": row,
                "item": row.get("item", "Unnamed item"),
                "seller": seller,
                "price": row.get("price", ""),
                "piece_type": row.get("piece_type", "").strip(),
                "description": row.get("short_description", "").strip(),
                "stock_by_day": stock_by_day,
                "card": None,
                "title_label": None,
                "stock_label": None,
                "price_label": None,
                "description_label": None,
                "stock_entry": None,
            }

            self.create_cached_item_card(cached_item)
            self.cached_items.append(cached_item)

        self.all_sellers = ["All sellers"] + sorted(sellers)

    def create_cached_item_card(self, cached_item):
        card = ctk.CTkFrame(self.main_scroll, corner_radius=14)
        card.grid_columnconfigure(0, weight=1)
        card.grid_columnconfigure(1, weight=0)
        card.grid_remove()

        title_label = ctk.CTkLabel(
            card,
            text=cached_item["item"],
            anchor="w",
            font=ctk.CTkFont(size=18, weight="bold"),
        )
        title_label.grid(row=0, column=0, columnspan=2, sticky="ew", padx=14, pady=(12, 4))

        seller_label = ctk.CTkLabel(
            card,
            text=f"Seller: {cached_item['seller']}",
            anchor="w",
            justify="left",
        )
        seller_label.grid(row=1, column=0, sticky="ew", padx=14, pady=(2, 0))

        stock_label = ctk.CTkLabel(
            card,
            text="",
            anchor="w",
            justify="left",
        )
        stock_label.grid(row=2, column=0, sticky="ew", padx=14, pady=(2, 0))

        price_label = ctk.CTkLabel(
            card,
            text="",
            anchor="w",
            justify="left",
        )
        price_label.grid(row=3, column=0, sticky="ew", padx=14, pady=(2, 0))

        description_label = ctk.CTkLabel(
            card,
            text=f"Description: {cached_item['description']}",
            anchor="w",
            justify="left",
            wraplength=760,
        )
        description_label.grid(row=4, column=0, sticky="ew", padx=14, pady=(2, 12))

        controls_frame = ctk.CTkFrame(card, fg_color="transparent")
        controls_frame.grid(row=1, column=1, rowspan=4, sticky="e", padx=14, pady=12)

        decrease_button = ctk.CTkButton(
            controls_frame,
            text="-1",
            width=48,
            command=lambda item=cached_item: self.adjust_numeric_stock(item, -1),
        )
        decrease_button.grid(row=0, column=0, padx=4, pady=4)

        increase_button = ctk.CTkButton(
            controls_frame,
            text="+1",
            width=48,
            command=lambda item=cached_item: self.adjust_numeric_stock(item, 1),
        )
        increase_button.grid(row=0, column=1, padx=4, pady=4)

        stock_entry = ctk.CTkEntry(
            controls_frame,
            width=170,
            placeholder_text="Manual stock edit",
        )
        stock_entry.grid(row=1, column=0, columnspan=2, padx=4, pady=(8, 4))

        cached_item["card"] = card
        cached_item["title_label"] = title_label
        cached_item["stock_label"] = stock_label
        cached_item["price_label"] = price_label
        cached_item["description_label"] = description_label
        cached_item["stock_entry"] = stock_entry

    def update_seller_dropdown(self):
        self.seller_dropdown.configure(values=self.all_sellers)
        self.seller_dropdown.set("All sellers")

    def on_seller_change(self, value):
        self.selected_seller = value
        self.refresh_visible_cards()

    def on_stock_toggle(self):
        self.show_out_of_stock = bool(self.stock_toggle.get())
        self.refresh_visible_cards()

    def previous_day(self):
        if self.current_day > 1:
            self.current_day -= 1
            self.update_day_label()
            self.refresh_visible_cards()

    def next_day(self):
        self.current_day += 1
        self.update_day_label()
        self.refresh_visible_cards()

    def update_day_label(self):
        self.day_label.configure(text=f"Day {self.current_day}")

    def get_price_modifier(self):
        value = self.price_modifier_entry.get().strip()

        if value in ("", "+", "-"):
            return 0

        try:
            return float(value)
        except ValueError:
            return 0

    def is_out_of_stock(self, stock_value):
        stock_text = str(stock_value).strip().lower()

        if stock_text in (
            "",
            "0",
            "none",
            "no",
            "not listed",
            "unavailable",
            "sold out",
            "esaurito",
            "non disponibile",
            "nessuno",
        ):
            return True

        if re.fullmatch(r"0+\s*", stock_text):
            return True

        return False

    def should_show_item(self, cached_item):
        if self.selected_seller != "All sellers" and cached_item["seller"] != self.selected_seller:
            return False

        stock_value = get_day_stock_from_dict(cached_item["stock_by_day"], self.current_day)

        if not self.show_out_of_stock and self.is_out_of_stock(stock_value):
            return False

        return True

    def refresh_visible_cards(self):
        """
        Fast refresh:
        - no widget destruction
        - no card recreation
        - no repeated stock parsing
        """
        if not self.cached_items:
            self.status_label.configure(text="")
            return

        self.visible_cached_items = []

        visible_grid_row = 0

        for cached_item in self.cached_items:
            card = cached_item["card"]

            if self.should_show_item(cached_item):
                self.update_card_for_current_day(cached_item)
                card.grid(
                    row=visible_grid_row,
                    column=0,
                    sticky="ew",
                    padx=8,
                    pady=8,
                )
                self.visible_cached_items.append(cached_item)
                visible_grid_row += 1
            else:
                card.grid_remove()

        self.status_label.configure(
            text=f"Showing {len(self.visible_cached_items)} / {len(self.cached_items)} items"
        )

        if len(self.visible_cached_items) == 0:
            self.show_no_items_message()
        else:
            self.hide_no_items_message()

    def show_no_items_message(self):
        if hasattr(self, "no_items_label") and self.no_items_label.winfo_exists():
            self.no_items_label.grid(row=0, column=0, padx=20, pady=40)
            return

        self.no_items_label = ctk.CTkLabel(
            self.main_scroll,
            text="No items match the current filters.",
            font=ctk.CTkFont(size=17),
        )
        self.no_items_label.grid(row=0, column=0, padx=20, pady=40)

    def hide_no_items_message(self):
        if hasattr(self, "no_items_label") and self.no_items_label.winfo_exists():
            self.no_items_label.grid_remove()

    def update_card_for_current_day(self, cached_item):
        stock_value = get_day_stock_from_dict(cached_item["stock_by_day"], self.current_day)

        cached_item["stock_label"].configure(
            text=f"Stock for G{self.current_day}: {stock_value}"
        )

        cached_item["stock_entry"].delete(0, "end")
        cached_item["stock_entry"].insert(
            0,
            "" if stock_value == "not listed" else stock_value,
        )

        self.update_single_price_label(cached_item)

    def update_single_price_label(self, cached_item):
        modifier = self.get_price_modifier()

        modified_price = apply_price_modifier(
            cached_item["price"],
            modifier,
        )

        piece_type = cached_item["piece_type"]
        base_price = cached_item["price"]

        if isinstance(modified_price, float):
            modified_price_text = f"{modified_price:.2f} {piece_type}".strip()
        else:
            modified_price_text = f"{modified_price} {piece_type}".strip()

        if modifier == 0:
            price_text = modified_price_text
        else:
            if modifier > 0:
                modifier_text = f"+{modifier:g}%"
            else:
                modifier_text = f"{modifier:g}%"

            price_text = f"{modified_price_text} ({modifier_text} from {base_price} {piece_type})".strip()

        cached_item["price_label"].configure(text=f"Price: {price_text}")

        piece_type = cached_item["piece_type"]

        if isinstance(modified_price, float):
            price_text = f"{modified_price:.2f} {piece_type}".strip()
        else:
            price_text = f"{modified_price} {piece_type}".strip()

        cached_item["price_label"].configure(text=f"Price: {price_text}")

    def update_visible_price_labels(self):
        for cached_item in self.visible_cached_items:
            self.update_single_price_label(cached_item)

    def set_cached_day_stock(self, cached_item, value):
        day_key = f"G{self.current_day}"
        cached_item["stock_by_day"][day_key] = str(value).strip()
        cached_item["row"]["stock"] = serialize_stock(cached_item["stock_by_day"])

    def adjust_numeric_stock(self, cached_item, amount):
        current_stock = get_day_stock_from_dict(
            cached_item["stock_by_day"],
            self.current_day,
        )

        if current_stock == "not listed":
            messagebox.showwarning(
                "Stock Not Listed",
                f"This item has no stock entry for G{self.current_day} yet.\n"
                "Use the manual stock edit field, then press Apply.",
            )
            return

        stripped_stock = str(current_stock).strip()

        if not re.fullmatch(r"\d+", stripped_stock):
            messagebox.showwarning(
                "Textual Stock",
                "This stock value is not numeric.\n"
                "Use the manual stock edit field, then press Apply.",
            )
            return

        new_value = max(0, int(stripped_stock) + amount)
        self.set_cached_day_stock(cached_item, new_value)

        self.update_card_for_current_day(cached_item)

        if not self.show_out_of_stock and self.is_out_of_stock(str(new_value)):
            self.refresh_visible_cards()

    def apply_visible_stock_edits(self):
        """
        Bottom-right Apply button.
        Applies the manual stock field for all currently visible items.
        """
        if not self.visible_cached_items:
            return

        changed_count = 0

        for cached_item in self.visible_cached_items:
            entry = cached_item["stock_entry"]
            new_value = entry.get().strip()

            if new_value == "":
                continue

            old_value = get_day_stock_from_dict(
                cached_item["stock_by_day"],
                self.current_day,
            )

            if str(old_value).strip() != new_value:
                self.set_cached_day_stock(cached_item, new_value)
                changed_count += 1

        self.refresh_visible_cards()

        self.status_label.configure(
            text=f"Applied {changed_count} stock edit(s). Showing {len(self.visible_cached_items)} / {len(self.cached_items)} items"
        )

    def save_csv(self):
        if not self.csv_path or not self.rows:
            return True

        try:
            with open(self.csv_path, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(
                    file,
                    fieldnames=self.fieldnames,
                    extrasaction="ignore",
                )

                writer.writeheader()

                for row in self.rows:
                    writer.writerow(row)

            print(f"Saved stock changes to: {self.csv_path}")
            return True

        except Exception as error:
            messagebox.showerror("Save Error", f"Could not save CSV:\n{error}")
            return False

    def on_close(self):
        if self.csv_path and self.rows:
            saved = self.save_csv()

            if saved:
                messagebox.showinfo("Saved", "Stock changes saved successfully.")
                self.destroy()
        else:
            self.destroy()


if __name__ == "__main__":
    app = MarketStockApp()
    app.mainloop()