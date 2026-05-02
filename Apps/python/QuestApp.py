import csv
import os
import math
import random
import sys
import customtkinter as ctk
from tkinter import filedialog, messagebox


CSV_DEFAULT_PATH = ""

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


QUEST_PAY = {
    "low": [120, "silver"],
    "medium": [180, "silver"],
    "high": [230, "silver"],
    "very high": [35, "gold"],
    "exceptional": [50, "gold"],
}


def roll_dice(base_value):
    lower_value = base_value * 0.85
    higher_value = base_value * 1.15
    return random.randint(int(lower_value), int(higher_value))

def detect_pay_tier(pay_text):
    pay_lower = str(pay_text).lower()

    # Important: "very high" must be checked before "high".
    if "very high" in pay_lower:
        return "very high"
    if "exceptional" in pay_lower:
        return "exceptional"
    if "medium" in pay_lower:
        return "medium"
    if "high" in pay_lower:
        return "high"
    if "low" in pay_lower:
        return "low"

    return None

def roll_reward_from_cached_pay(quest, current_day):
    """
    Reward roll is calculated from cached quest reward data.
    Rerolling deletes the cached reward result and calls this again.
    """
    pay_tier = quest.get("pay_tier")
    raw_reward = quest.get("reward", "")
    completion_time = quest.get("completion_time", "")

    if not pay_tier or pay_tier not in QUEST_PAY:
        return f"reward: {raw_reward}"

    base_value, currency = QUEST_PAY[pay_tier]
    base = roll_dice(base_value)

    if "full" in completion_time.lower() or "giornata" in completion_time.lower():
        base *= 1.5

    base *= 1 + 0.4 * math.floor(current_day / 5)

    return f"{pay_tier} reward: {int(base)} {currency} coins"

def quest_is_available(quest, current_day):
    return quest["day"] <= current_day < quest["day"] + quest["duration"]

def load_data_from_csv(csv_path):
    quests = []
    current_day = 1
    error_message = ""

    if not csv_path:
        return quests, current_day, error_message

    if not os.path.exists(csv_path):
        return quests, current_day, f"CSV file not found: {csv_path}"

    try:
        with open(csv_path, newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            required_fields = [
                "day",
                "type",
                "quest_name",
                "issuer",
                "reward",
                "completion_time",
                "duration",
                "descrizione",
                "notes",
            ]

            if not reader.fieldnames:
                return quests, current_day, "CSV has no header row."

            missing_fields = [
                field for field in required_fields
                if field not in reader.fieldnames
            ]

            if missing_fields:
                return (
                    quests,
                    current_day,
                    f"CSV missing required columns: {', '.join(missing_fields)}",
                )

            for row_number, row in enumerate(reader, start=2):
                raw_day = str(row.get("day", "")).strip()

                if raw_day == "DAY_COUNTER":
                    try:
                        current_day = int(str(row.get("duration", "1")).strip())
                    except ValueError:
                        current_day = 1
                    continue

                try:
                    day = int(raw_day)
                    duration = int(str(row.get("duration", "1")).strip())
                except ValueError:
                    continue

                reward = str(row.get("reward", "")).strip()

                quests.append(
                    {
                        "row_id": len(quests),
                        "day": day,
                        "type": str(row.get("type", "")).strip(),
                        "quest_name": str(row.get("quest_name", "")).strip(),
                        "issuer": str(row.get("issuer", "")).strip(),
                        "reward": reward,
                        "pay_tier": detect_pay_tier(reward),
                        "completion_time": str(row.get("completion_time", "")).strip(),
                        "duration": duration,
                        "descrizione": str(row.get("descrizione", "")).strip(),
                        "notes": str(row.get("notes", "")).strip(),
                    }
                )

    except Exception as error:
        error_message = f"Could not load CSV: {error}"

    return quests, current_day, error_message

class QuestApp:
    def __init__(self, root, csv_path=""):
        self.root = root
        self.root.title("Quest Tracker")
        self.root.geometry("850x580")
        self.root.minsize(720, 480)

        self.csv_path = ""
        self.quests = []
        self.current_day = 1
        self.error_message = ""

        # Reward cache:
        # key = (day, quest row_id)
        # value = rolled reward string
        self.reward_cache = {}

        # UI cache:
        # one persistent card per quest after CSV load
        self.cached_cards = []
        self.visible_cards = []

        self.message_card = None
        self.message_title_label = None
        self.message_body_label = None

        self.root.protocol("WM_DELETE_WINDOW", self.quit_app)

        self.build_layout()

        if csv_path:
            self.load_csv_file(csv_path)
        else:
            self.show_empty_startup()

    def build_layout(self):
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # TOP BAR
        self.top_frame = ctk.CTkFrame(self.root, corner_radius=0)
        self.top_frame.grid(row=0, column=0, sticky="ew")
        self.top_frame.grid_columnconfigure(0, weight=1)
        self.top_frame.grid_columnconfigure(1, weight=0)

        title_frame = ctk.CTkFrame(self.top_frame, fg_color="transparent")
        title_frame.grid(row=0, column=0, sticky="w", padx=14, pady=10)

        self.day_label = ctk.CTkLabel(
            title_frame,
            text="Quest Tracker",
            font=ctk.CTkFont(size=22, weight="bold"),
        )
        self.day_label.pack(anchor="w")

        self.subtitle_label = ctk.CTkLabel(
            title_frame,
            text="No CSV loaded",
            font=ctk.CTkFont(size=13),
            text_color=("gray35", "gray70"),
        )
        self.subtitle_label.pack(anchor="w")

        # TOP RIGHT BUTTONS
        top_button_frame = ctk.CTkFrame(self.top_frame, fg_color="transparent")
        top_button_frame.grid(row=0, column=1, sticky="e", padx=14, pady=10)

        self.reroll_button = ctk.CTkButton(
            top_button_frame,
            text="Reroll Rewards",
            command=self.reroll_rewards,
        )
        self.reroll_button.pack(side="left", padx=4)

        self.load_button = ctk.CTkButton(
            top_button_frame,
            text="Load / Swap CSV",
            command=self.choose_csv_file,
        )
        self.load_button.pack(side="left", padx=4)

        # MAIN QUEST LIST
        self.scroll_frame = ctk.CTkScrollableFrame(self.root)
        self.scroll_frame.grid(row=1, column=0, sticky="nsew", padx=12, pady=10)
        self.scroll_frame.grid_columnconfigure(0, weight=1)

        # BOTTOM BAR
        self.bottom_frame = ctk.CTkFrame(self.root, corner_radius=0)
        self.bottom_frame.grid(row=2, column=0, sticky="ew")
        self.bottom_frame.grid_columnconfigure(0, weight=1)

        self.status_label = ctk.CTkLabel(
            self.bottom_frame,
            text="",
            anchor="w",
        )
        self.status_label.grid(row=0, column=0, sticky="ew", padx=12, pady=10)

        bottom_button_frame = ctk.CTkFrame(self.bottom_frame, fg_color="transparent")
        bottom_button_frame.grid(row=0, column=1, sticky="e", padx=10, pady=10)

        self.prev_button = ctk.CTkButton(
            bottom_button_frame,
            text="Previous Day",
            command=self.prev_day,
        )
        self.prev_button.pack(side="left", padx=4)

        self.next_button = ctk.CTkButton(
            bottom_button_frame,
            text="Next Day",
            command=self.next_day,
        )
        self.next_button.pack(side="left", padx=4)

        self.quit_button = ctk.CTkButton(
            bottom_button_frame,
            text="Quit",
            command=self.quit_app,
        )
        self.quit_button.pack(side="left", padx=4)

    def choose_csv_file(self):
        path = filedialog.askopenfilename(
            title="Select quest CSV",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
        )

        if not path:
            return

        self.load_csv_file(path)

    def load_csv_file(self, path):
        self.clear_cached_ui()

        self.csv_path = path
        self.quests, self.current_day, self.error_message = load_data_from_csv(path)

        self.reward_cache.clear()

        self.build_full_cache_after_csv_load()
        self.refresh_visible_cards()

    def clear_cached_ui(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        self.cached_cards = []
        self.visible_cards = []

        self.message_card = None
        self.message_title_label = None
        self.message_body_label = None

    def build_full_cache_after_csv_load(self):
        """
        Expensive phase done once after CSV load.

        Creates every quest card one time.
        After that, next/previous day only shows/hides existing cards and updates reward labels.
        """
        if self.error_message or not self.quests:
            return

        for row_index, quest in enumerate(self.quests):
            card_data = self.create_cached_quest_card(quest)
            card_data["card"].grid(row=row_index, column=0, sticky="ew", padx=6, pady=5)
            card_data["card"].grid_remove()

            self.cached_cards.append(card_data)

    def create_cached_quest_card(self, quest):
        frame = ctk.CTkFrame(self.scroll_frame)
        frame.grid_columnconfigure(0, weight=1)

        header_label = ctk.CTkLabel(
            frame,
            text="",
            font=ctk.CTkFont(size=16, weight="bold"),
            anchor="w",
        )
        header_label.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 2))

        eta_reward_label = ctk.CTkLabel(
            frame,
            text="",
            font=ctk.CTkFont(size=13),
            anchor="w",
            text_color=("gray25", "gray75"),
        )
        eta_reward_label.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 6))

        description_label = ctk.CTkLabel(
            frame,
            text="",
            wraplength=780,
            justify="left",
            anchor="w",
        )
        description_label.grid(row=2, column=0, sticky="ew", padx=12, pady=(0, 6))

        notes_label = ctk.CTkLabel(
            frame,
            text="",
            wraplength=780,
            justify="left",
            anchor="w",
            text_color=("gray35", "gray70"),
        )
        notes_label.grid(row=3, column=0, sticky="ew", padx=12, pady=(0, 10))

        return {
            "quest": quest,
            "card": frame,
            "header_label": header_label,
            "eta_reward_label": eta_reward_label,
            "description_label": description_label,
            "notes_label": notes_label,
        }
    
    def show_empty_startup(self):
        self.day_label.configure(text="Quest Tracker")
        self.subtitle_label.configure(text="No CSV loaded")
        self.status_label.configure(text="")
        self.show_message_card("No CSV loaded", "Load a quest CSV to begin.")

    def refresh_visible_cards(self):
        self.update_static_labels()

        if not self.csv_path:
            self.hide_all_cards()
            self.show_message_card("No CSV loaded", "Load a quest CSV to begin.")
            self.status_label.configure(text="")
            return

        if self.error_message:
            self.hide_all_cards()
            self.show_message_card("Error", self.error_message)
            self.status_label.configure(text="")
            return

        if not self.quests:
            self.hide_all_cards()
            self.show_message_card("No quests", "The CSV is empty or contains no valid quests.")
            self.status_label.configure(text="")
            return

        self.hide_message_card()

        self.visible_cards = []
        visible_row = 0

        for card_data in self.cached_cards:
            quest = card_data["quest"]
            card = card_data["card"]

            if quest_is_available(quest, self.current_day):
                self.update_card_for_current_day(card_data)

                card.grid(
                    row=visible_row,
                    column=0,
                    sticky="ew",
                    padx=6,
                    pady=5,
                )

                self.visible_cards.append(card_data)
                visible_row += 1
            else:
                card.grid_remove()

        if not self.visible_cards:
            self.show_message_card("No quests available", "No quests available today.")

        self.status_label.configure(
            text=f"Showing {len(self.visible_cards)} / {len(self.cached_cards)} quests"
        )

    def update_static_labels(self):
        if self.csv_path:
            self.day_label.configure(text=f"Quest Tracker — Day {self.current_day}")
            self.subtitle_label.configure(text=f"CSV: {self.csv_path}")
        else:
            self.day_label.configure(text="Quest Tracker")
            self.subtitle_label.configure(text="No CSV loaded")

    def update_card_for_current_day(self, card_data):
        quest = card_data["quest"]

        quest_type = quest.get("type", "").strip() or "Unknown type"
        quest_name = quest.get("quest_name", "").strip() or "Unnamed quest"
        issuer = quest.get("issuer", "").strip() or "Unknown issuer"
        completion_time = quest.get("completion_time", "").strip() or "Unknown"
        rolled_reward = self.get_reward(quest)
        descrizione = quest.get("descrizione", "").strip()
        notes = quest.get("notes", "").strip()

        card_data["header_label"].configure(
            text=f"{quest_type} - {quest_name} - Issued by: {issuer}"
        )

        card_data["eta_reward_label"].configure(
            text=f"ETA: {completion_time}, reward: {rolled_reward}"
        )

        card_data["description_label"].configure(
            text=descrizione
        )

        if notes and notes.lower() not in ["none", "nessuno", "no", "n/a", "-"]:
            card_data["notes_label"].configure(text=f"Notes: {notes}")
            card_data["notes_label"].grid()
        else:
            card_data["notes_label"].grid_remove()

    def get_reward(self, quest):
        key = (self.current_day, quest["row_id"])

        if key not in self.reward_cache:
            self.reward_cache[key] = roll_reward_from_cached_pay(quest, self.current_day)

        return self.reward_cache[key]

    def reroll_rewards(self):
        keys_to_delete = [
            key for key in self.reward_cache
            if key[0] == self.current_day
        ]

        for key in keys_to_delete:
            del self.reward_cache[key]

        for card_data in self.visible_cards:
            self.update_card_for_current_day(card_data)

    def next_day(self):
        self.current_day += 1
        self.refresh_visible_cards()

    def prev_day(self):
        self.current_day = max(1, self.current_day - 1)
        self.refresh_visible_cards()

    def hide_all_cards(self):
        for card_data in self.cached_cards:
            card_data["card"].grid_remove()

    def show_message_card(self, title, message):
        if self.message_card is None or not self.message_card.winfo_exists():
            self.message_card = ctk.CTkFrame(self.scroll_frame)
            self.message_card.grid_columnconfigure(0, weight=1)

            self.message_title_label = ctk.CTkLabel(
                self.message_card,
                text=title,
                font=ctk.CTkFont(size=18, weight="bold"),
                anchor="w",
            )
            self.message_title_label.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 2))

            self.message_body_label = ctk.CTkLabel(
                self.message_card,
                text=message,
                wraplength=760,
                justify="left",
                anchor="w",
            )
            self.message_body_label.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 12))
        else:
            self.message_title_label.configure(text=title)
            self.message_body_label.configure(text=message)

        self.message_card.grid(row=0, column=0, sticky="ew", padx=8, pady=8)

    def hide_message_card(self):
        if self.message_card is not None and self.message_card.winfo_exists():
            self.message_card.grid_remove()

    def quit_app(self):
        self.root.destroy()


def main():
    csv_path = sys.argv[1] if len(sys.argv) > 1 else CSV_DEFAULT_PATH

    root = ctk.CTk()
    QuestApp(root, csv_path)
    root.mainloop()


if __name__ == "__main__":
    main()