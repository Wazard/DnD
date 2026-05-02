import csv
import os
import sys
from dataclasses import dataclass
from typing import Dict, List, Optional

import customtkinter as ctk
from tkinter import filedialog


CSV_DEFAULT_PATH = ""
PERIODI_ORDINATI = ["Mattina", "Pomeriggio", "Sera", "Notte"]
PERIODO_TUTTI = "Tutti"
ENDING_TUTTE = "Tutte"
GENERIC_ENDINGS = {"", "all", "qualsiasi", "*", "tutte"}

REQUIRED_FIELDS = {
    "giorno",
    "periodo",
    "luogo",
    "npc",
    "tiri",
    "presenza_fight",
    "descrizione_dettagliata",
    "loot",
    "curr_ending",
}

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


@dataclass
class Encounter:
    giorno: int
    periodo: str
    luogo: str
    npc: str
    tiri: str
    presenza_fight: str
    descrizione_dettagliata: str
    loot: str
    curr_ending: str


class EncounterManager:
    def __init__(self, csv_path: str = ""):
        self.csv_path = csv_path
        self.encounters: List[Encounter] = []

        self.giorno_corrente = 1
        self.ending_corrente = ENDING_TUTTE
        self.periodo_corrente = PERIODO_TUTTI

        self.error_message = ""

        # Cache data
        self.giorni_cache: List[int] = []
        self.endings_cache: List[str] = [ENDING_TUTTE]
        self.encounters_by_day: Dict[int, List[Encounter]] = {}

        if self.csv_path:
            self.load_csv(self.csv_path)

    def load_csv(self, csv_path: Optional[str] = None):
        if csv_path is not None:
            self.csv_path = csv_path

        self.encounters.clear()
        self.error_message = ""

        self.giorni_cache = []
        self.endings_cache = [ENDING_TUTTE]
        self.encounters_by_day = {}

        if not self.csv_path:
            self.error_message = ""
            return

        if not os.path.exists(self.csv_path):
            self.error_message = f"File CSV non trovato: {self.csv_path}"
            return

        try:
            with open(self.csv_path, mode="r", encoding="utf-8-sig", newline="") as file:
                reader = csv.DictReader(file)

                current_fields = set(reader.fieldnames or [])
                missing = REQUIRED_FIELDS - current_fields

                if missing:
                    self.error_message = "Campi mancanti nel CSV: " + ", ".join(sorted(missing))
                    return

                for row_number, row in enumerate(reader, start=2):
                    try:
                        giorno = int((row.get("giorno") or "").strip())
                    except ValueError:
                        self.error_message = f"Giorno non valido alla riga {row_number}: {row.get('giorno')}"
                        continue

                    encounter = Encounter(
                        giorno=giorno,
                        periodo=(row.get("periodo") or "").strip(),
                        luogo=(row.get("luogo") or "").strip(),
                        npc=(row.get("npc") or "").strip(),
                        tiri=(row.get("tiri") or "").strip(),
                        presenza_fight=(row.get("presenza_fight") or "").strip(),
                        descrizione_dettagliata=(row.get("descrizione_dettagliata") or "").strip(),
                        loot=(row.get("loot") or "").strip(),
                        curr_ending=(row.get("curr_ending") or "").strip(),
                    )

                    self.encounters.append(encounter)

            self.build_data_cache()

            if self.giorni_cache:
                if self.giorno_corrente not in self.giorni_cache:
                    self.giorno_corrente = self.giorni_cache[0]
                else:
                    self.giorno_corrente = max(
                        min(self.giorno_corrente, self.giorni_cache[-1]),
                        self.giorni_cache[0],
                    )
            else:
                self.giorno_corrente = 1

            if self.ending_corrente not in self.endings_cache:
                self.ending_corrente = ENDING_TUTTE

        except Exception as error:
            self.error_message = f"Errore durante il caricamento del CSV: {error}"

    def build_data_cache(self):
        self.giorni_cache = sorted(set(encounter.giorno for encounter in self.encounters))

        endings = sorted(
            set(
                encounter.curr_ending
                for encounter in self.encounters
                if encounter.curr_ending
                and encounter.curr_ending.lower().strip() not in GENERIC_ENDINGS
            )
        )

        self.endings_cache = [ENDING_TUTTE] + endings

        self.encounters_by_day = {giorno: [] for giorno in self.giorni_cache}

        for encounter in self.encounters:
            self.encounters_by_day.setdefault(encounter.giorno, []).append(encounter)

    def get_giorni(self) -> List[int]:
        return self.giorni_cache

    def get_endings(self, include_all: bool = False) -> List[str]:
        if include_all:
            return self.endings_cache

        return [ending for ending in self.endings_cache if ending != ENDING_TUTTE]

    def encounter_matches_ending(self, encounter: Encounter) -> bool:
        encounter_ending = encounter.curr_ending.lower().strip()
        current = self.ending_corrente.lower().strip()

        if self.ending_corrente == ENDING_TUTTE:
            return True

        return encounter_ending == current or encounter_ending in GENERIC_ENDINGS

    def encounter_matches_periodo(self, encounter: Encounter) -> bool:
        return self.periodo_corrente == PERIODO_TUTTI or encounter.periodo == self.periodo_corrente

    def encounter_is_visible(self, encounter: Encounter) -> bool:
        if encounter.giorno != self.giorno_corrente:
            return False

        if not self.encounter_matches_ending(encounter):
            return False

        if not self.encounter_matches_periodo(encounter):
            return False

        return True

    def get_visible_periods(self) -> List[str]:
        if self.periodo_corrente == PERIODO_TUTTI:
            return PERIODI_ORDINATI

        return [self.periodo_corrente]

    def next_day(self):
        giorni = self.get_giorni()

        if not giorni:
            return

        try:
            current_index = giorni.index(self.giorno_corrente)
        except ValueError:
            self.giorno_corrente = giorni[0]
            return

        if current_index < len(giorni) - 1:
            self.giorno_corrente = giorni[current_index + 1]

    def previous_day(self):
        giorni = self.get_giorni()

        if not giorni:
            return

        try:
            current_index = giorni.index(self.giorno_corrente)
        except ValueError:
            self.giorno_corrente = giorni[0]
            return

        if current_index > 0:
            self.giorno_corrente = giorni[current_index - 1]

    def set_ending(self, ending: str):
        self.ending_corrente = ending

    def set_periodo(self, periodo: str):
        self.periodo_corrente = periodo


class EncounterViewerApp:
    def __init__(self, root: ctk.CTk, csv_path: str = ""):
        self.root = root
        self.manager = EncounterManager()

        self.cached_cards = []
        self.period_headers = {}
        self.message_card = None
        self.message_title_label = None
        self.message_body_label = None

        self.root.title("Encounter Viewer")
        self.root.geometry("1100x720")
        self.root.minsize(880, 560)

        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        self.build_layout()
        self.update_dropdowns()
        self.update_display_static_state()

        if csv_path:
            self.load_csv_file(csv_path)
        else:
            self.show_message_card(
                "Nessun CSV caricato",
                "Carica un file CSV per iniziare.",
            )

    def build_layout(self):
        self.top_frame = ctk.CTkFrame(self.root, corner_radius=0)
        self.top_frame.grid(row=0, column=0, sticky="ew")
        self.top_frame.grid_columnconfigure(0, weight=1)

        title_frame = ctk.CTkFrame(self.top_frame, fg_color="transparent")
        title_frame.grid(row=0, column=0, sticky="w", padx=14, pady=10)

        self.title_label = ctk.CTkLabel(
            title_frame,
            text="Encounter Viewer",
            font=ctk.CTkFont(size=24, weight="bold"),
        )
        self.title_label.pack(anchor="w")

        self.subtitle_label = ctk.CTkLabel(
            title_frame,
            text="Nessun CSV caricato",
            font=ctk.CTkFont(size=13),
            text_color=("gray35", "gray70"),
        )
        self.subtitle_label.pack(anchor="w")

        filters_frame = ctk.CTkFrame(self.top_frame, fg_color="transparent")
        filters_frame.grid(row=0, column=1, sticky="e", padx=14, pady=10)

        ctk.CTkLabel(filters_frame, text="Ending").grid(row=0, column=0, sticky="w", padx=(0, 8))

        self.ending_menu = ctk.CTkOptionMenu(
            filters_frame,
            values=[ENDING_TUTTE],
            command=self.on_ending_change,
            width=190,
        )
        self.ending_menu.grid(row=1, column=0, padx=(0, 12))

        ctk.CTkLabel(filters_frame, text="Periodo").grid(row=0, column=1, sticky="w", padx=(0, 8))

        self.periodo_menu = ctk.CTkOptionMenu(
            filters_frame,
            values=[PERIODO_TUTTI] + PERIODI_ORDINATI,
            command=self.on_periodo_change,
            width=150,
        )
        self.periodo_menu.grid(row=1, column=1)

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

        self.prev_button = ctk.CTkButton(
            button_frame,
            text="← Giorno precedente",
            command=self.previous_day,
        )
        self.prev_button.pack(side="left", padx=5)

        self.next_button = ctk.CTkButton(
            button_frame,
            text="Giorno successivo →",
            command=self.next_day,
        )
        self.next_button.pack(side="left", padx=5)

        self.load_button = ctk.CTkButton(
            button_frame,
            text="Carica / cambia CSV",
            command=self.choose_csv_file,
        )
        self.load_button.pack(side="left", padx=5)

        self.reload_button = ctk.CTkButton(
            button_frame,
            text="Ricarica CSV",
            command=self.reload_csv,
        )
        self.reload_button.pack(side="left", padx=5)

        self.quit_button = ctk.CTkButton(
            button_frame,
            text="Esci",
            command=self.root.destroy,
        )
        self.quit_button.pack(side="left", padx=5)

    def choose_csv_file(self):
        path = filedialog.askopenfilename(
            title="Seleziona CSV incontri",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
        )

        if not path:
            return

        self.load_csv_file(path)

    def load_csv_file(self, path: str):
        self.clear_cached_cards()

        self.manager = EncounterManager(path)

        self.update_dropdowns()
        self.build_full_ui_cache_after_csv_load()
        self.update_display_static_state()
        self.refresh_visible_cards()

    def reload_csv(self):
        if not self.manager.csv_path:
            self.choose_csv_file()
            return

        self.load_csv_file(self.manager.csv_path)

    def clear_cached_cards(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        self.cached_cards = []
        self.period_headers = {}
        self.message_card = None
        self.message_title_label = None
        self.message_body_label = None

    def build_full_ui_cache_after_csv_load(self):
        """
        Expensive phase done once after CSV load.

        Creates:
        - one persistent header for each period
        - one persistent card for every encounter

        Day/ending/period changes only call grid/grid_remove on existing widgets.
        """
        if self.manager.error_message or not self.manager.encounters:
            return

        row_index = 0

        for periodo in PERIODI_ORDINATI:
            header = ctk.CTkLabel(
                self.scroll_frame,
                text=periodo.upper(),
                font=ctk.CTkFont(size=18, weight="bold"),
                anchor="w",
            )
            header.grid(row=row_index, column=0, sticky="ew", padx=8, pady=(14, 4))
            header.grid_remove()

            self.period_headers[periodo] = {
                "widget": header,
                "row": row_index,
            }

            row_index += 1

            for encounter in self.manager.encounters:
                if encounter.periodo != periodo:
                    continue

                card = self.create_encounter_card(self.scroll_frame, encounter)
                card.grid(row=row_index, column=0, sticky="ew", padx=6, pady=6)
                card.grid_remove()

                self.cached_cards.append(
                    {
                        "encounter": encounter,
                        "card": card,
                        "base_row": row_index,
                    }
                )

                row_index += 1

        # Encounters with non-standard period values go after standard periods.
        for encounter in self.manager.encounters:
            if encounter.periodo in PERIODI_ORDINATI:
                continue

            card = self.create_encounter_card(self.scroll_frame, encounter)
            card.grid(row=row_index, column=0, sticky="ew", padx=6, pady=6)
            card.grid_remove()

            self.cached_cards.append(
                {
                    "encounter": encounter,
                    "card": card,
                    "base_row": row_index,
                }
            )

            row_index += 1

    def update_dropdowns(self):
        endings = self.manager.get_endings(include_all=True)

        if not endings:
            endings = [ENDING_TUTTE]

        self.ending_menu.configure(values=endings)
        self.ending_menu.set(self.manager.ending_corrente)

        periodi = [PERIODO_TUTTI] + PERIODI_ORDINATI
        self.periodo_menu.configure(values=periodi)
        self.periodo_menu.set(self.manager.periodo_corrente)

    def on_ending_change(self, value: str):
        self.manager.set_ending(value)
        self.refresh_visible_cards()

    def on_periodo_change(self, value: str):
        self.manager.set_periodo(value)
        self.refresh_visible_cards()

    def next_day(self):
        self.manager.next_day()
        self.refresh_visible_cards()

    def previous_day(self):
        self.manager.previous_day()
        self.refresh_visible_cards()

    def update_display_static_state(self):
        self.title_label.configure(
            text=f"Encounter Viewer — Giorno {self.manager.giorno_corrente}"
        )

        if self.manager.csv_path:
            self.subtitle_label.configure(
                text=(
                    f"CSV: {self.manager.csv_path}   |   "
                    f"Ending: {self.manager.ending_corrente}   |   "
                    f"Periodo: {self.manager.periodo_corrente}"
                )
            )
        else:
            self.subtitle_label.configure(text="Nessun CSV caricato")

    def refresh_visible_cards(self):
        self.update_display_static_state()

        if not self.manager.csv_path:
            self.hide_all_cached_widgets()
            self.show_message_card("Nessun CSV caricato", "Carica un file CSV per iniziare.")
            self.status_label.configure(text="")
            return

        if self.manager.error_message:
            self.hide_all_cached_widgets()
            self.show_message_card("Errore", self.manager.error_message)
            self.status_label.configure(text="")
            return

        if not self.manager.encounters:
            self.hide_all_cached_widgets()
            self.show_message_card(
                "Nessuna Encounter",
                "Il CSV è vuoto oppure non contiene Encounter valide.",
            )
            self.status_label.configure(text="")
            return

        self.hide_message_card()

        visible_count = 0
        period_has_visible = {periodo: False for periodo in PERIODI_ORDINATI}
        visible_periods = set(self.manager.get_visible_periods())

        for cached in self.cached_cards:
            encounter = cached["encounter"]
            card = cached["card"]

            should_show = self.manager.encounter_is_visible(encounter)

            if should_show:
                if encounter.periodo in PERIODI_ORDINATI:
                    period_has_visible[encounter.periodo] = True

                card.grid()
                visible_count += 1
            else:
                card.grid_remove()

        for periodo, header_data in self.period_headers.items():
            header = header_data["widget"]

            should_show_header = (
                self.manager.periodo_corrente == PERIODO_TUTTI
                and periodo in visible_periods
                and period_has_visible.get(periodo, False)
            )

            if should_show_header:
                header.grid()
            else:
                header.grid_remove()

        if visible_count == 0:
            self.hide_all_cached_widgets()
            self.show_message_card(
                "Nessuna Encounter",
                "Non ci sono Encounter per questo giorno, periodo e ending.",
            )

        self.status_label.configure(
            text=f"Mostrate {visible_count} / {len(self.cached_cards)} encounter"
        )

    def hide_all_cached_widgets(self):
        for cached in self.cached_cards:
            cached["card"].grid_remove()

        for header_data in self.period_headers.values():
            header_data["widget"].grid_remove()

    def show_message_card(self, title: str, message: str):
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
                wraplength=900,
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

    def create_encounter_card(self, parent, encounter: Encounter) -> ctk.CTkFrame:
        card = ctk.CTkFrame(parent)
        card.grid_columnconfigure(0, weight=1)

        title = encounter.luogo if encounter.luogo else "Luogo non specificato"

        if encounter.npc:
            title += f" — {encounter.npc}"

        ctk.CTkLabel(
            card,
            text=title,
            font=ctk.CTkFont(size=16, weight="bold"),
            anchor="w",
        ).grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 3))

        meta_parts = []

        if encounter.presenza_fight:
            meta_parts.append(f"Fight: {encounter.presenza_fight}")

        if encounter.tiri:
            meta_parts.append(f"Tiri: {encounter.tiri}")

        if encounter.curr_ending:
            meta_parts.append(f"Ending: {encounter.curr_ending}")

        if meta_parts:
            ctk.CTkLabel(
                card,
                text="   |   ".join(meta_parts),
                text_color=("gray35", "gray70"),
                anchor="w",
                justify="left",
                wraplength=940,
            ).grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 6))

        if encounter.descrizione_dettagliata:
            ctk.CTkLabel(
                card,
                text=encounter.descrizione_dettagliata,
                justify="left",
                anchor="w",
                wraplength=970,
            ).grid(row=2, column=0, sticky="ew", padx=12, pady=(0, 8))

        if encounter.loot:
            ctk.CTkLabel(
                card,
                text=f"Loot: {encounter.loot}",
                justify="left",
                anchor="w",
                wraplength=970,
            ).grid(row=3, column=0, sticky="ew", padx=12, pady=(0, 10))

        return card


def main():
    csv_path = sys.argv[1] if len(sys.argv) > 1 else CSV_DEFAULT_PATH

    root = ctk.CTk()
    EncounterViewerApp(root, csv_path)
    root.mainloop()


if __name__ == "__main__":
    main()
