import csv
import os
import sys
import customtkinter as ctk
from tkinter import filedialog, messagebox


CSV_DEFAULT_PATH = ""

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


EXPECTED_HEADERS = [
    "Faction",
    "Name",
    "race",
    "role",
    "description",
    "personality",
    "campaign_usage",
    "player_vision",
    "appear_day",
]


SORT_OPTIONS = [
    "Faction",
    "Name",
    "Appear Day",
    "Role",
]


def safe_int(value, default=1):
    try:
        return int(str(value).strip())
    except (ValueError, TypeError):
        return default


def normalize_text(value):
    return str(value or "").strip()


def faction_sort_key(faction, faction_order=None):
    """
    Sort factions dynamically.

    If faction_order is provided, it is built from the currently loaded CSV
    in first-appearance order. New factions can be added directly in the CSV
    without changing this app. Unknown/blank factions are placed at the end.
    """
    faction_text = normalize_text(faction)
    faction_lower = faction_text.lower()

    if faction_order:
        for index, known_faction in enumerate(faction_order):
            if faction_lower == known_faction.lower():
                return (index, faction_lower)

        return (len(faction_order), faction_lower)

    return (0, faction_lower)


def npc_is_available(npc, selected_day, ignore_day_filter):
    if ignore_day_filter:
        return True

    # Show NPCs that have appeared by the selected day.
    # Example: an NPC with appear_day 5 is visible on day 5 and onward.
    return npc["appear_day"] <= selected_day


def load_npcs_from_csv(csv_path):
    npcs = []
    error_message = ""

    if not csv_path:
        return npcs, error_message

    if not os.path.exists(csv_path):
        return npcs, f"CSV file not found: {csv_path}"

    try:
        with open(csv_path, newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                return npcs, "CSV is empty or missing headers."

            missing_headers = [header for header in EXPECTED_HEADERS if header not in reader.fieldnames]
            if missing_headers:
                return npcs, "CSV is missing required headers: " + ", ".join(missing_headers)

            for row_number, row in enumerate(reader, start=2):
                name = normalize_text(row.get("Name"))
                faction = normalize_text(row.get("Faction"))

                if not name and not faction:
                    continue

                npcs.append(
                    {
                        "row_id": len(npcs),
                        "faction": faction,
                        "name": name or f"Unnamed NPC row {row_number}",
                        "race": normalize_text(row.get("race")),
                        "role": normalize_text(row.get("role")),
                        "description": normalize_text(row.get("description")),
                        "personality": normalize_text(row.get("personality")),
                        "campaign_usage": normalize_text(row.get("campaign_usage")),
                        "player_vision": normalize_text(row.get("player_vision")),
                        "appear_day": safe_int(row.get("appear_day"), default=1),
                    }
                )

    except Exception as error:
        error_message = f"Could not load CSV: {error}"

    return npcs, error_message


def save_npcs_to_csv(csv_path, npcs):
    if not csv_path:
        return True

    try:
        with open(csv_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=EXPECTED_HEADERS)
            writer.writeheader()

            for npc in npcs:
                writer.writerow(
                    {
                        "Faction": npc.get("faction", ""),
                        "Name": npc.get("name", ""),
                        "race": npc.get("race", ""),
                        "role": npc.get("role", ""),
                        "description": npc.get("description", ""),
                        "personality": npc.get("personality", ""),
                        "campaign_usage": npc.get("campaign_usage", ""),
                        "player_vision": npc.get("player_vision", ""),
                        "appear_day": npc.get("appear_day", 1),
                    }
                )

        return True

    except Exception as error:
        messagebox.showerror("Save Error", f"Could not save CSV:\n{error}")
        return False


class NPCViewerApp:
    def __init__(self, root, csv_path=""):
        self.root = root
        self.root.title("NPC Viewer")
        self.root.geometry("980x680")
        self.root.minsize(820, 540)

        self.csv_path = ""
        self.npcs = []
        self.error_message = ""
        self.has_unsaved_changes = False

        self.selected_day = 1
        self.ignore_day_filter = False
        self.sort_mode = "Faction"
        self.faction_filter = "All factions"
        self.faction_order = []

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

        self.top_frame = ctk.CTkFrame(self.root, corner_radius=0)
        self.top_frame.grid(row=0, column=0, sticky="ew")
        self.top_frame.grid_columnconfigure(0, weight=1)

        title_frame = ctk.CTkFrame(self.top_frame, fg_color="transparent")
        title_frame.grid(row=0, column=0, sticky="w", padx=14, pady=10)

        self.title_label = ctk.CTkLabel(
            title_frame,
            text="NPC Viewer",
            font=ctk.CTkFont(size=22, weight="bold"),
        )
        self.title_label.pack(anchor="w")

        self.subtitle_label = ctk.CTkLabel(
            title_frame,
            text="No CSV loaded",
            font=ctk.CTkFont(size=13),
            text_color=("gray35", "gray70"),
        )
        self.subtitle_label.pack(anchor="w")

        controls_frame = ctk.CTkFrame(self.top_frame, fg_color="transparent")
        controls_frame.grid(row=0, column=1, sticky="e", padx=14, pady=10)

        day_frame = ctk.CTkFrame(controls_frame, fg_color="transparent")
        day_frame.pack(side="left", padx=(0, 10))

        ctk.CTkLabel(day_frame, text="Day").pack(anchor="w")

        self.day_option = ctk.CTkOptionMenu(
            day_frame,
            values=[str(day) for day in range(1, 31)],
            command=self.on_day_changed,
            width=90,
        )
        self.day_option.set(str(self.selected_day))
        self.day_option.pack(anchor="w")

        faction_frame = ctk.CTkFrame(controls_frame, fg_color="transparent")
        faction_frame.pack(side="left", padx=(0, 10))

        ctk.CTkLabel(faction_frame, text="Faction").pack(anchor="w")

        self.faction_option = ctk.CTkOptionMenu(
            faction_frame,
            values=["All factions"],
            command=self.on_faction_changed,
            width=210,
        )
        self.faction_option.set(self.faction_filter)
        self.faction_option.pack(anchor="w")

        sort_frame = ctk.CTkFrame(controls_frame, fg_color="transparent")
        sort_frame.pack(side="left", padx=(0, 10))

        ctk.CTkLabel(sort_frame, text="Sort by").pack(anchor="w")

        self.sort_option = ctk.CTkOptionMenu(
            sort_frame,
            values=SORT_OPTIONS,
            command=self.on_sort_changed,
            width=130,
        )
        self.sort_option.set(self.sort_mode)
        self.sort_option.pack(anchor="w")

        self.ignore_day_switch = ctk.CTkSwitch(
            controls_frame,
            text="Ignore day",
            command=self.on_ignore_day_toggled,
        )
        self.ignore_day_switch.pack(side="left", padx=(4, 0), pady=(18, 0))

        self.scroll_frame = ctk.CTkScrollableFrame(self.root)
        self.scroll_frame.grid(row=1, column=0, sticky="nsew", padx=12, pady=10)
        self.scroll_frame.grid_columnconfigure(0, weight=1)

        self.bottom_frame = ctk.CTkFrame(self.root, corner_radius=0)
        self.bottom_frame.grid(row=2, column=0, sticky="ew")
        self.bottom_frame.grid_columnconfigure(0, weight=1)

        self.status_label = ctk.CTkLabel(
            self.bottom_frame,
            text="",
            anchor="w",
        )
        self.status_label.grid(row=0, column=0, sticky="ew", padx=12, pady=10)

        button_frame = ctk.CTkFrame(self.bottom_frame, fg_color="transparent")
        button_frame.grid(row=0, column=1, sticky="e", padx=10, pady=10)

        self.apply_button = ctk.CTkButton(
            button_frame,
            text="Apply",
            command=self.apply_changes,
        )
        self.apply_button.pack(side="left", padx=4)

        self.load_button = ctk.CTkButton(
            button_frame,
            text="Load / Swap CSV",
            command=self.choose_csv_file,
        )
        self.load_button.pack(side="left", padx=4)

        self.quit_button = ctk.CTkButton(
            button_frame,
            text="Quit",
            command=self.quit_app,
        )
        self.quit_button.pack(side="left", padx=4)

    def choose_csv_file(self):
        path = filedialog.askopenfilename(
            title="Select NPC CSV",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
        )

        if not path:
            return

        if not self.confirm_discard_or_save_changes():
            return

        self.load_csv_file(path)

    def load_csv_file(self, path):
        self.clear_cached_ui()

        self.csv_path = path
        self.npcs, self.error_message = load_npcs_from_csv(path)
        self.has_unsaved_changes = False
        self.faction_order = self.get_factions_in_csv_order()

        self.update_faction_filter_options()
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


    def get_factions_in_csv_order(self):
        """Return unique factions exactly as they appear in the loaded CSV."""
        seen = set()
        factions = []

        for npc in self.npcs:
            faction = npc.get("faction", "")
            faction_key = faction.lower()

            if faction and faction_key not in seen:
                seen.add(faction_key)
                factions.append(faction)

        return factions

    def update_faction_filter_options(self):
        # Faction list is fully dynamic and comes from the loaded CSV.
        # Order is first appearance in the file, so the CSV controls the app.
        values = ["All factions"] + self.faction_order

        if self.faction_filter not in values:
            self.faction_filter = "All factions"

        self.faction_option.configure(values=values)
        self.faction_option.set(self.faction_filter)

    def npc_matches_faction_filter(self, npc):
        if self.faction_filter == "All factions":
            return True

        return npc["faction"] == self.faction_filter

    def build_full_cache_after_csv_load(self):
        if self.error_message or not self.npcs:
            return

        for row_index, npc in enumerate(self.npcs):
            card_data = self.create_cached_npc_card(npc)
            card_data["card"].grid(row=row_index, column=0, sticky="ew", padx=6, pady=5)
            card_data["card"].grid_remove()
            self.cached_cards.append(card_data)

    def create_cached_npc_card(self, npc):
        frame = ctk.CTkFrame(self.scroll_frame)
        frame.grid_columnconfigure(0, weight=1)

        header_frame = ctk.CTkFrame(frame, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=(8, 1))
        header_frame.grid_columnconfigure(0, weight=1)

        title_label = ctk.CTkLabel(
            header_frame,
            text=npc["name"],
            font=ctk.CTkFont(size=16, weight="bold"),
            anchor="w",
        )
        title_label.grid(row=0, column=0, sticky="ew")

        appear_day_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        appear_day_frame.grid(row=0, column=1, sticky="e", padx=(8, 0))

        ctk.CTkLabel(
            appear_day_frame,
            text="Appear day",
            font=ctk.CTkFont(size=12),
            text_color=("gray35", "gray70"),
        ).pack(side="left", padx=(0, 6))

        appear_day_entry = ctk.CTkEntry(
            appear_day_frame,
            width=58,
            justify="center",
        )
        appear_day_entry.insert(0, str(npc["appear_day"]))
        appear_day_entry.pack(side="left")
        appear_day_entry.bind("<Return>", lambda _event: self.apply_changes())
        appear_day_entry.bind("<KeyRelease>", lambda _event: self.mark_unsaved_change())

        meta_label = ctk.CTkLabel(
            frame,
            text=self.format_meta(npc),
            font=ctk.CTkFont(size=13),
            text_color=("gray30", "gray70"),
            anchor="w",
        )
        meta_label.grid(row=1, column=0, sticky="ew", padx=10, pady=(0, 6))

        description_label = ctk.CTkLabel(
            frame,
            text=f"Description: {npc['description'] or '-'}",
            wraplength=880,
            justify="left",
            anchor="w",
        )
        description_label.grid(row=2, column=0, sticky="ew", padx=10, pady=(0, 4))

        personality_label = ctk.CTkLabel(
            frame,
            text=f"Personality: {npc['personality'] or '-'}",
            wraplength=880,
            justify="left",
            anchor="w",
        )
        personality_label.grid(row=3, column=0, sticky="ew", padx=10, pady=(0, 4))

        usage_label = ctk.CTkLabel(
            frame,
            text=f"Campaign usage: {npc['campaign_usage'] or '-'}",
            wraplength=880,
            justify="left",
            anchor="w",
        )
        usage_label.grid(row=4, column=0, sticky="ew", padx=10, pady=(0, 4))

        vision_label = ctk.CTkLabel(
            frame,
            text=f"Player vision: {npc['player_vision'] or '-'}",
            wraplength=880,
            justify="left",
            anchor="w",
            text_color=("gray25", "gray75"),
        )
        vision_label.grid(row=5, column=0, sticky="ew", padx=10, pady=(0, 10))

        return {
            "npc": npc,
            "card": frame,
            "title_label": title_label,
            "appear_day_entry": appear_day_entry,
            "meta_label": meta_label,
            "description_label": description_label,
            "personality_label": personality_label,
            "usage_label": usage_label,
            "vision_label": vision_label,
        }

    def format_meta(self, npc):
        parts = []

        if npc["faction"]:
            parts.append(npc["faction"])
        if npc["race"]:
            parts.append(npc["race"])
        if npc["role"]:
            parts.append(npc["role"])

        return " • ".join(parts) if parts else "No faction / race / role"

    def get_sorted_cards(self):
        cards = list(self.cached_cards)

        if self.sort_mode == "Faction":
            cards.sort(
                key=lambda card: (
                    faction_sort_key(card["npc"]["faction"], self.faction_order),
                    card["npc"]["appear_day"],
                    card["npc"]["name"].lower(),
                )
            )
        elif self.sort_mode == "Name":
            cards.sort(key=lambda card: card["npc"]["name"].lower())
        elif self.sort_mode == "Appear Day":
            cards.sort(
                key=lambda card: (
                    card["npc"]["appear_day"],
                    faction_sort_key(card["npc"]["faction"], self.faction_order),
                    card["npc"]["name"].lower(),
                )
            )
        elif self.sort_mode == "Role":
            cards.sort(
                key=lambda card: (
                    card["npc"]["role"].lower(),
                    faction_sort_key(card["npc"]["faction"], self.faction_order),
                    card["npc"]["name"].lower(),
                )
            )

        return cards

    def refresh_visible_cards(self):
        self.update_static_labels()

        if not self.csv_path:
            self.hide_all_cards()
            self.show_message_card("No CSV loaded", "Load an NPC CSV to begin.")
            self.status_label.configure(text="")
            return

        if self.error_message:
            self.hide_all_cards()
            self.show_message_card("Error", self.error_message)
            self.status_label.configure(text="")
            return

        if not self.npcs:
            self.hide_all_cards()
            self.show_message_card("No NPCs", "The CSV is empty or contains no valid NPCs.")
            self.status_label.configure(text="")
            return

        self.hide_message_card()
        self.hide_all_cards()

        sorted_cards = self.get_sorted_cards()
        self.visible_cards = []
        visible_row = 0

        for card_data in sorted_cards:
            npc = card_data["npc"]
            card = card_data["card"]

            if (
                npc_is_available(npc, self.selected_day, self.ignore_day_filter)
                and self.npc_matches_faction_filter(npc)
            ):
                self.update_card_for_current_day(card_data)
                card.grid(row=visible_row, column=0, sticky="ew", padx=6, pady=5)
                self.visible_cards.append(card_data)
                visible_row += 1

        if not self.visible_cards:
            self.show_message_card(
                "No NPCs visible",
                "No NPCs match the current filters. Turn on 'Ignore day' or change faction to show more NPCs.",
            )

        self.refresh_status_label()

    def update_card_for_current_day(self, card_data):
        npc = card_data["npc"]
        card_data["title_label"].configure(text=npc["name"])
        entry = card_data["appear_day_entry"]
        current_value = entry.get().strip()
        expected_value = str(npc["appear_day"])
        if current_value != expected_value and not self.has_unsaved_changes:
            entry.delete(0, "end")
            entry.insert(0, expected_value)
        card_data["meta_label"].configure(text=self.format_meta(npc))

    def update_static_labels(self):
        self.title_label.configure(text=f"NPC Viewer — Day {self.selected_day}")

        if self.csv_path:
            self.subtitle_label.configure(text=f"CSV: {self.csv_path}")
        else:
            self.subtitle_label.configure(text="No CSV loaded")

        self.day_option.set(str(self.selected_day))

    def on_day_changed(self, value):
        self.selected_day = max(1, min(30, safe_int(value, default=self.selected_day)))
        self.refresh_visible_cards()

    def on_sort_changed(self, value):
        self.sort_mode = value
        self.refresh_visible_cards()

    def on_faction_changed(self, value):
        self.faction_filter = value
        self.refresh_visible_cards()

    def on_ignore_day_toggled(self):
        self.ignore_day_filter = bool(self.ignore_day_switch.get())
        self.refresh_visible_cards()


    def collect_appear_day_edits(self):
        updated_any = False

        for card_data in self.cached_cards:
            npc = card_data["npc"]
            entry = card_data["appear_day_entry"]
            raw_value = entry.get().strip()

            new_day = safe_int(raw_value, default=None)
            if new_day is None or new_day < 1 or new_day > 30:
                messagebox.showerror(
                    "Invalid appear_day",
                    f"{npc['name']} has invalid appear_day: {raw_value!r}.\nUse a number from 1 to 30.",
                )
                return False, False

            if npc["appear_day"] != new_day:
                npc["appear_day"] = new_day
                updated_any = True

        return True, updated_any

    def apply_changes(self):
        if not self.csv_path:
            messagebox.showinfo("No CSV loaded", "Load an NPC CSV before applying changes.")
            return

        ok, updated_any = self.collect_appear_day_edits()
        if not ok:
            return

        if not updated_any and not self.has_unsaved_changes:
            self.status_label.configure(text="No appear_day changes to apply.")
            return

        if save_npcs_to_csv(self.csv_path, self.npcs):
            self.has_unsaved_changes = False
            self.faction_order = self.get_factions_in_csv_order()
            self.update_faction_filter_options()
            self.refresh_visible_cards()
            self.status_label.configure(text="Changes applied and CSV saved.")

    def mark_unsaved_change(self):
        self.has_unsaved_changes = True
        self.refresh_status_label()

    def refresh_status_label(self):
        day_filter_text = "ignoring day" if self.ignore_day_filter else f"appear_day <= {self.selected_day}"
        faction_filter_text = self.faction_filter
        unsaved_text = " — Unsaved appear_day edits" if self.has_unsaved_changes else ""
        self.status_label.configure(
            text=(
                f"Showing {len(self.visible_cards)} / {len(self.cached_cards)} NPCs — "
                f"Day filter: {day_filter_text} — Faction: {faction_filter_text} — Sort: {self.sort_mode}"
                f"{unsaved_text}"
            )
        )

    def confirm_discard_or_save_changes(self):
        if not self.has_unsaved_changes:
            return True

        choice = messagebox.askyesnocancel(
            "Unsaved changes",
            "You have unsaved appear_day edits.\n\nYes = apply and save them\nNo = discard them\nCancel = stay here",
        )

        if choice is None:
            return False

        if choice is True:
            self.apply_changes()
            return not self.has_unsaved_changes

        return True

    def hide_all_cards(self):
        for card_data in self.cached_cards:
            card_data["card"].grid_remove()

    def show_empty_startup(self):
        self.title_label.configure(text="NPC Viewer")
        self.subtitle_label.configure(text="No CSV loaded")
        self.status_label.configure(text="")
        self.show_message_card("No CSV loaded", "Load an NPC CSV to begin.")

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
                wraplength=860,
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
        if not self.confirm_discard_or_save_changes():
            return
        self.root.destroy()


def main():
    csv_path = sys.argv[1] if len(sys.argv) > 1 else CSV_DEFAULT_PATH

    root = ctk.CTk()
    NPCViewerApp(root, csv_path)
    root.mainloop()


if __name__ == "__main__":
    main()
