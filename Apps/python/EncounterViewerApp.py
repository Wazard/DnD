import csv
import os
import sys
import re
import unicodedata
from difflib import SequenceMatcher
from dataclasses import dataclass
from typing import Dict, List, Optional, Set

import customtkinter as ctk
from tkinter import filedialog


CSV_DEFAULT_PATH = ""

PERIODI_ORDINATI = ["Mattina", "Pomeriggio", "Sera", "Notte"]
PERIODO_TUTTI = "Tutti"
LUOGO_TUTTI = "Tutti"
ENDING_TUTTE = "Tutte"

GENERIC_ENDINGS = {"", "all", "qualsiasi", "*", "tutte", "tutti"}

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

# Stable macro-locations for the city map.
# You may override them from the CSV using a metadata row such as:
# MACRO_LUOGHI,"Distretto nobiliare;Porto;Distretto dei magazzini;Piazza mercato"
DEFAULT_MACRO_LUOGHI = [
    "Distretto nobiliare",
    "Porto",
    "Distretto dei magazzini",
    "Distretto dei mercanti",
    "Piazza mercato",
    "Tempio di Sarenrae",
    "Distretto residenziale",
    "Bassifondi",
    "Distretto militare",
    "Cappella abbandonata",
    "Foresta a nord-est",
    "Mercato nero",
]

MACRO_METADATA_KEYS = {
    "macro_luoghi",
    "macroluoghi",
    "macro luoghi",
    "macro_locations",
    "macrolocations",
    "luoghi_macro",
    "luoghi macro",
}

STOPWORDS_LUOGO = {
    "a", "ad", "al", "alla", "alle", "allo", "ai", "agli",
    "da", "dal", "dalla", "dalle", "dei", "del", "della", "delle",
    "di", "il", "la", "lo", "i", "gli", "le", "e", "o",
    "zona", "area", "distretto", "quartiere", "settore", "presso", "vicino",
}

# Aliases are intentionally macro-location based, not raw CSV-location based.
# This lets dirty sub-locations like "magazzini - scarico" or "banco di armi al mercato"
# appear under the right macro filter without requiring identical text in the CSV.
DEFAULT_MACRO_ALIASES = {
    "Distretto nobiliare": [
        "nobiliare", "nobili", "nobile", "villa", "ville", "palazzo nobiliare",
    ],
    "Porto": [
        "porto", "molo", "moli", "banchina", "banchine", "darsena", "attracco", "attracchi",
    ],
    "Distretto dei magazzini": [
        "magazzini", "magazzino", "deposito", "depositi", "stoccaggio", "warehouse", "warehouses",
    ],
    "Distretto dei mercanti": [
        "distretto mercanti", "distretto dei mercanti", "mercanti", "mercante", "commercianti", "contratti mercantili",
    ],
    "Piazza mercato": [
        "piazza mercato", "piazza", "fontana", "banco", "banchi", "bancarella", "bancarelle",
        "bottega", "botteghe", "mercato", "banco al mercato", "banco di armi", "bottega di pozioni",
    ],
    "Tempio di Sarenrae": [
        "tempio", "sarenrae", "santuario", "chiesa di sarenrae",
    ],
    "Distretto residenziale": [
        "residenziale", "abitativo", "abitazioni", "case", "quartiere residenziale",
    ],
    "Bassifondi": [
        "bassifondi", "slum", "slums", "vicoli poveri", "baraccopoli",
    ],
    "Distretto militare": [
        "militare", "caserma", "caserme", "barracks", "addestramento", "campo addestramento",
    ],
    "Cappella abbandonata": [
        "cappella", "chiesa abbandonata", "cappella abbandonata", "chiesa vecchia",
    ],
    "Foresta a nord-est": [
        "foresta", "bosco", "strada forestale", "nord est", "nord-est", "nordest",
    ],
    "Mercato nero": [
        "mercato nero", "conceria", "sottobanco", "clandestino", "contrabbando", "mercato clandestino",
    ],
}

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


@dataclass(frozen=True)
class Encounter:
    row_id: int
    giorno: int
    periodo: str
    luogo: str
    npc: str
    tiri: str
    presenza_fight: str
    descrizione_dettagliata: str
    loot: str
    curr_ending: str


def normalize(value: object) -> str:
    return str(value or "").strip()


def lower_key(value: object) -> str:
    return normalize(value).lower()


def normalize_for_location_match(value: object) -> str:
    """Normalize text for robust whole-word location matching."""
    text = normalize(value).lower()
    text = unicodedata.normalize("NFKD", text)
    text = "".join(char for char in text if not unicodedata.combining(char))
    text = text.replace("/", " ").replace("-", " ").replace("_", " ")
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def location_tokens(value: object) -> List[str]:
    text = normalize_for_location_match(value)
    return text.split() if text else []


def meaningful_location_tokens(value: object) -> List[str]:
    return [
        token
        for token in location_tokens(value)
        if token and token not in STOPWORDS_LUOGO and len(token) >= 3
    ]


def fuzzy_token_match(left: str, right: str) -> bool:
    """Small typo tolerance, useful for cases like magazzivi/magazzini."""
    if left == right:
        return True

    if len(left) < 5 or len(right) < 5:
        return False

    return SequenceMatcher(None, left, right).ratio() >= 0.84


def alias_matches_location(alias: str, luogo: str) -> bool:
    """Match alias against a raw CSV location by phrase or whole-token logic."""
    alias_norm = normalize_for_location_match(alias)
    luogo_norm = normalize_for_location_match(luogo)

    if not alias_norm or not luogo_norm:
        return False

    # Multi-word aliases must appear as whole normalized phrases.
    if " " in alias_norm:
        return re.search(rf"(?<!\w){re.escape(alias_norm)}(?!\w)", luogo_norm) is not None

    return any(fuzzy_token_match(alias_norm, token) for token in location_tokens(luogo_norm))


def macro_luogo_matches_location(macro_luogo: str, luogo: str) -> bool:
    """
    Semi-intelligent macro-location filter.

    It uses:
    - explicit macro aliases;
    - whole-word matching;
    - light typo tolerance;
    - careful special handling for Piazza mercato vs Mercato nero.

    Important behavior:
    - "porto / magazzini" matches both Porto and Distretto dei magazzini.
    - "bottega di pozioni" matches Piazza mercato through the explicit alias "bottega".
    - "banco di armi al mercato" matches Piazza mercato through "banco" and "mercato".
    - "Mercato nero" does not match Piazza mercato just because it contains "mercato".
    """
    if macro_luogo == LUOGO_TUTTI:
        return True

    macro_norm = normalize_for_location_match(macro_luogo)
    luogo_norm = normalize_for_location_match(luogo)

    if not macro_norm or not luogo_norm:
        return False

    luogo_token_set = set(location_tokens(luogo_norm))

    # Handle the dangerous Mercado pair first.
    # Mercato nero must be exact/alias-based, not a generic "mercato" match.
    if macro_norm == "mercato nero":
        aliases = DEFAULT_MACRO_ALIASES.get("Mercato nero", [])
        return any(alias_matches_location(alias, luogo_norm) for alias in aliases)

    # Piazza mercato can match generic marketplace words, BUT must not steal "Mercato nero".
    if macro_norm == "piazza mercato":
        if "mercato" in luogo_token_set and "nero" in luogo_token_set:
            return False

        piazza_aliases = DEFAULT_MACRO_ALIASES.get("Piazza mercato", [])
        return any(alias_matches_location(alias, luogo_norm) for alias in piazza_aliases)

    # Exact aliases for known macro-locations.
    aliases = DEFAULT_MACRO_ALIASES.get(macro_luogo, [])
    if any(alias_matches_location(alias, luogo_norm) for alias in aliases):
        return True

    # Generic fallback for custom CSV-defined macro-locations.
    # Example: macro "Distretto dei magazzini" matches "Magazzini - mediazione"
    # because they share "magazzini" as a whole meaningful token.
    macro_tokens = meaningful_location_tokens(macro_luogo)
    luogo_tokens_list = meaningful_location_tokens(luogo)

    return any(
        fuzzy_token_match(macro_token, luogo_token)
        for macro_token in macro_tokens
        for luogo_token in luogo_tokens_list
    )


def extract_macro_luoghi_from_metadata_row(row: Dict[str, str]) -> List[str]:
    """
    Allow optional CSV-defined macro-locations without recompiling the app.

    Supported examples in any row:
    MACRO_LUOGHI,"Porto;Distretto dei magazzini;Piazza mercato"

    or a cell like:
    MACRO_LUOGHI: Porto;Distretto dei magazzini;Piazza mercato
    """
    values = [normalize(value) for value in row.values() if normalize(value)]
    if not values:
        return []

    normalized_values = [normalize_for_location_match(value) for value in values]
    contains_metadata_key = any(value in MACRO_METADATA_KEYS for value in normalized_values)
    inline_metadata_values = [
        value for value in values
        if ":" in value and normalize_for_location_match(value.split(":", 1)[0]) in MACRO_METADATA_KEYS
    ]

    if not contains_metadata_key and not inline_metadata_values:
        return []

    raw_macro_texts = []

    for value in inline_metadata_values:
        raw_macro_texts.append(value.split(":", 1)[1])

    for value, value_norm in zip(values, normalized_values):
        if value_norm not in MACRO_METADATA_KEYS:
            raw_macro_texts.append(value)

    macros = []
    seen = set()

    for raw_text in raw_macro_texts:
        for part in raw_text.split(";"):
            macro = normalize(part)
            macro_key = normalize_for_location_match(macro)

            if not macro or macro_key in MACRO_METADATA_KEYS or macro_key in seen:
                continue

            seen.add(macro_key)
            macros.append(macro)

    return macros


class EncounterManager:
    """Data/cache layer only. No UI calls here."""

    def __init__(self):
        self.csv_path = ""
        self.encounters: List[Encounter] = []
        self.error_message = ""
        self.warning_message = ""

        self.giorno_corrente = 1
        self.ending_corrente = ENDING_TUTTE
        self.periodo_corrente = PERIODO_TUTTI
        self.luogo_corrente = LUOGO_TUTTI

        self.giorni_cache: List[int] = []
        self.endings_cache: List[str] = [ENDING_TUTTE]
        self.macro_luoghi_config: List[str] = list(DEFAULT_MACRO_LUOGHI)
        self.luoghi_cache: List[str] = [LUOGO_TUTTI] + self.macro_luoghi_config
        self.encounters_by_day: Dict[int, List[Encounter]] = {}

    def reset_loaded_data(self):
        self.encounters = []
        self.error_message = ""
        self.warning_message = ""
        self.giorni_cache = []
        self.endings_cache = [ENDING_TUTTE]
        self.macro_luoghi_config = list(DEFAULT_MACRO_LUOGHI)
        self.luoghi_cache = [LUOGO_TUTTI] + self.macro_luoghi_config
        self.encounters_by_day = {}

    def load_csv_data(self, csv_path: str):
        """Read the CSV once and rebuild data indexes. No recursion, no widgets."""
        self.csv_path = csv_path
        self.reset_loaded_data()

        if not self.csv_path:
            return

        if not os.path.exists(self.csv_path):
            self.error_message = f"File CSV non trovato: {self.csv_path}"
            return

        skipped_rows = []
        metadata_macros: List[str] = []

        try:
            with open(self.csv_path, mode="r", encoding="utf-8-sig", newline="") as file:
                reader = csv.DictReader(file)
                fieldnames = reader.fieldnames or []
                missing = REQUIRED_FIELDS - set(fieldnames)

                if missing:
                    self.error_message = "Campi mancanti nel CSV: " + ", ".join(sorted(missing))
                    return

                for row_number, row in enumerate(reader, start=2):
                    row_macros = extract_macro_luoghi_from_metadata_row(row)
                    if row_macros:
                        metadata_macros = row_macros
                        continue

                    raw_day = normalize(row.get("giorno"))
                    if not raw_day:
                        skipped_rows.append(row_number)
                        continue

                    try:
                        giorno = int(raw_day)
                    except ValueError:
                        skipped_rows.append(row_number)
                        continue

                    self.encounters.append(
                        Encounter(
                            row_id=len(self.encounters),
                            giorno=giorno,
                            periodo=normalize(row.get("periodo")),
                            luogo=normalize(row.get("luogo")),
                            npc=normalize(row.get("npc")),
                            tiri=normalize(row.get("tiri")),
                            presenza_fight=normalize(row.get("presenza_fight")),
                            descrizione_dettagliata=normalize(row.get("descrizione_dettagliata")),
                            loot=normalize(row.get("loot")),
                            curr_ending=normalize(row.get("curr_ending")),
                        )
                    )

            if metadata_macros:
                self.macro_luoghi_config = metadata_macros

            if skipped_rows:
                preview = ", ".join(str(row) for row in skipped_rows[:8])
                suffix = "..." if len(skipped_rows) > 8 else ""
                self.warning_message = f"Righe saltate per giorno mancante/non valido: {preview}{suffix}"

            self.rebuild_indexes()
            self.normalize_filters_after_load()

        except Exception as error:
            self.error_message = f"Errore durante il caricamento del CSV: {error}"

    def rebuild_indexes(self):
        """One linear pass over encounters. This is the main data cache."""
        giorni: Set[int] = set()
        endings: List[str] = []
        endings_seen: Set[str] = set()
        by_day: Dict[int, List[Encounter]] = {}

        for encounter in self.encounters:
            giorni.add(encounter.giorno)
            by_day.setdefault(encounter.giorno, []).append(encounter)

            ending = encounter.curr_ending
            ending_key = lower_key(ending)
            if ending and ending_key not in GENERIC_ENDINGS and ending_key not in endings_seen:
                endings_seen.add(ending_key)
                endings.append(ending)

        period_rank = {periodo: index for index, periodo in enumerate(PERIODI_ORDINATI)}
        for encounters in by_day.values():
            encounters.sort(key=lambda e: (period_rank.get(e.periodo, 999), e.periodo, e.row_id))

        self.giorni_cache = sorted(giorni)
        self.endings_cache = [ENDING_TUTTE] + endings
        self.luoghi_cache = [LUOGO_TUTTI] + self.macro_luoghi_config
        self.encounters_by_day = by_day

    def normalize_filters_after_load(self):
        if self.giorni_cache:
            if self.giorno_corrente not in self.giorni_cache:
                self.giorno_corrente = self.giorni_cache[0]
        else:
            self.giorno_corrente = 1

        if self.ending_corrente not in self.endings_cache:
            self.ending_corrente = ENDING_TUTTE

        if self.luogo_corrente not in self.luoghi_cache:
            self.luogo_corrente = LUOGO_TUTTI

        if self.periodo_corrente not in [PERIODO_TUTTI] + PERIODI_ORDINATI:
            self.periodo_corrente = PERIODO_TUTTI

    def get_endings(self) -> List[str]:
        return self.endings_cache or [ENDING_TUTTE]

    def get_luoghi(self) -> List[str]:
        return self.luoghi_cache or [LUOGO_TUTTI]

    def get_giorni(self) -> List[int]:
        return self.giorni_cache

    def get_current_day_encounters(self) -> List[Encounter]:
        return self.encounters_by_day.get(self.giorno_corrente, [])

    def next_day(self):
        giorni = self.get_giorni()
        if not giorni:
            return
        try:
            index = giorni.index(self.giorno_corrente)
        except ValueError:
            self.giorno_corrente = giorni[0]
            return
        if index < len(giorni) - 1:
            self.giorno_corrente = giorni[index + 1]

    def previous_day(self):
        giorni = self.get_giorni()
        if not giorni:
            return
        try:
            index = giorni.index(self.giorno_corrente)
        except ValueError:
            self.giorno_corrente = giorni[0]
            return
        if index > 0:
            self.giorno_corrente = giorni[index - 1]

    def set_ending(self, ending: str):
        self.ending_corrente = ending

    def set_periodo(self, periodo: str):
        self.periodo_corrente = periodo

    def set_luogo(self, luogo: str):
        self.luogo_corrente = luogo

    def encounter_matches_ending(self, encounter: Encounter) -> bool:
        if self.ending_corrente == ENDING_TUTTE:
            return True

        encounter_ending = lower_key(encounter.curr_ending)
        selected_ending = lower_key(self.ending_corrente)

        return encounter_ending == selected_ending or encounter_ending in GENERIC_ENDINGS

    def encounter_matches_periodo(self, encounter: Encounter) -> bool:
        return self.periodo_corrente == PERIODO_TUTTI or encounter.periodo == self.periodo_corrente

    def encounter_matches_luogo(self, encounter: Encounter) -> bool:
        return macro_luogo_matches_location(self.luogo_corrente, encounter.luogo)

    def encounter_is_visible(self, encounter: Encounter) -> bool:
        return (
            encounter.giorno == self.giorno_corrente
            and self.encounter_matches_ending(encounter)
            and self.encounter_matches_periodo(encounter)
            and self.encounter_matches_luogo(encounter)
        )


class EncounterViewerApp:
    def __init__(self, root: ctk.CTk, csv_path: str = ""):
        self.root = root
        self.manager = EncounterManager()

        # Startup UI cache: cards are created once after CSV load, then reused.
        # No recursive reload calls; day/filter changes only grid/grid_remove existing widgets.
        self.card_cache: Dict[int, ctk.CTkFrame] = {}
        self.visible_cards: List[ctk.CTkFrame] = []
        self.period_headers: Dict[str, ctk.CTkLabel] = {}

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
            self.show_message_card("Nessun CSV caricato", "Carica un file CSV per iniziare.")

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
            width=180,
        )
        self.ending_menu.grid(row=1, column=0, padx=(0, 12))

        ctk.CTkLabel(filters_frame, text="Periodo").grid(row=0, column=1, sticky="w", padx=(0, 8))
        self.periodo_menu = ctk.CTkOptionMenu(
            filters_frame,
            values=[PERIODO_TUTTI] + PERIODI_ORDINATI,
            command=self.on_periodo_change,
            width=140,
        )
        self.periodo_menu.grid(row=1, column=1, padx=(0, 12))

        ctk.CTkLabel(filters_frame, text="Macro-luogo").grid(row=0, column=2, sticky="w", padx=(0, 8))
        self.luogo_menu = ctk.CTkOptionMenu(
            filters_frame,
            values=[LUOGO_TUTTI],
            command=self.on_luogo_change,
            width=230,
        )
        self.luogo_menu.grid(row=1, column=2)

        self.scroll_frame = ctk.CTkScrollableFrame(self.root)
        self.scroll_frame.grid(row=1, column=0, sticky="nsew", padx=12, pady=10)
        self.scroll_frame.grid_columnconfigure(0, weight=1)

        self.bottom_frame = ctk.CTkFrame(self.root, corner_radius=0)
        self.bottom_frame.grid(row=2, column=0, sticky="ew")
        self.bottom_frame.grid_columnconfigure(0, weight=1)

        self.status_label = ctk.CTkLabel(self.bottom_frame, text="", anchor="w")
        self.status_label.grid(row=0, column=0, sticky="ew", padx=12, pady=10)

        button_frame = ctk.CTkFrame(self.bottom_frame, fg_color="transparent")
        button_frame.grid(row=0, column=1, sticky="e", padx=10, pady=10)

        self.prev_button = ctk.CTkButton(button_frame, text="← Giorno precedente", command=self.previous_day)
        self.prev_button.pack(side="left", padx=5)

        self.next_button = ctk.CTkButton(button_frame, text="Giorno successivo →", command=self.next_day)
        self.next_button.pack(side="left", padx=5)

        self.load_button = ctk.CTkButton(button_frame, text="Carica / cambia CSV", command=self.choose_csv_file)
        self.load_button.pack(side="left", padx=5)

        self.quit_button = ctk.CTkButton(button_frame, text="Esci", command=self.root.destroy)
        self.quit_button.pack(side="left", padx=5)

    def choose_csv_file(self):
        path = filedialog.askopenfilename(
            title="Seleziona CSV incontri",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
        )
        if path:
            self.load_csv_file(path)

    def load_csv_file(self, path: str):
        """Public load entry point. It delegates to a non-recursive pipeline once."""
        self.run_load_pipeline(path)

    def run_load_pipeline(self, path: str):
        """
        Non-recursive load pipeline:
        - clear old UI cache
        - read CSV once
        - build all cached cards once
        - rebuild filter dropdowns once
        - refresh visible cards once

        No method in this pipeline calls load_csv_file or reload_csv again.
        """
        self.clear_ui_cache()
        self.manager.load_csv_data(path)
        self.build_full_ui_cache_after_csv_load()
        self.update_dropdowns()
        self.refresh_visible_cards()

    def clear_ui_cache(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        self.card_cache.clear()
        self.visible_cards.clear()
        self.period_headers.clear()

        self.message_card = None
        self.message_title_label = None
        self.message_body_label = None

    def build_full_ui_cache_after_csv_load(self):
        """Create every header/card once at load time; later changes only show/hide cached widgets."""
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
            self.period_headers[periodo] = header
            row_index += 1

            for encounter in self.manager.encounters:
                if encounter.periodo != periodo:
                    continue

                card = self.create_encounter_card(self.scroll_frame, encounter)
                card.grid(row=row_index, column=0, sticky="ew", padx=6, pady=6)
                card.grid_remove()
                self.card_cache[encounter.row_id] = card
                row_index += 1

        # Non-standard periods go after standard periods.
        for encounter in self.manager.encounters:
            if encounter.periodo in PERIODI_ORDINATI:
                continue

            card = self.create_encounter_card(self.scroll_frame, encounter)
            card.grid(row=row_index, column=0, sticky="ew", padx=6, pady=6)
            card.grid_remove()
            self.card_cache[encounter.row_id] = card
            row_index += 1

    def update_dropdowns(self):
        endings = self.manager.get_endings()
        self.ending_menu.configure(values=endings)
        self.ending_menu.set(self.manager.ending_corrente)

        periodi = [PERIODO_TUTTI] + PERIODI_ORDINATI
        self.periodo_menu.configure(values=periodi)
        self.periodo_menu.set(self.manager.periodo_corrente)

        luoghi = self.manager.get_luoghi()
        self.luogo_menu.configure(values=luoghi)
        self.luogo_menu.set(self.manager.luogo_corrente)

    def on_ending_change(self, value: str):
        self.manager.set_ending(value)
        self.refresh_visible_cards()

    def on_periodo_change(self, value: str):
        self.manager.set_periodo(value)
        self.refresh_visible_cards()

    def on_luogo_change(self, value: str):
        self.manager.set_luogo(value)
        self.refresh_visible_cards()

    def next_day(self):
        self.manager.next_day()
        self.refresh_visible_cards()

    def previous_day(self):
        self.manager.previous_day()
        self.refresh_visible_cards()

    def update_display_static_state(self):
        self.title_label.configure(text=f"Encounter Viewer — Giorno {self.manager.giorno_corrente}")

        if self.manager.csv_path:
            warning = f"   |   {self.manager.warning_message}" if self.manager.warning_message else ""
            self.subtitle_label.configure(
                text=(
                    f"CSV: {self.manager.csv_path}   |   "
                    f"Ending: {self.manager.ending_corrente}   |   "
                    f"Periodo: {self.manager.periodo_corrente}   |   "
                    f"Luogo: {self.manager.luogo_corrente}"
                    f"{warning}"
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
            self.show_message_card("Nessuna Encounter", "Il CSV è vuoto oppure non contiene Encounter valide.")
            self.status_label.configure(text="")
            return

        self.hide_message_card()
        self.hide_all_cached_widgets()

        visible_count = 0
        period_has_visible = {periodo: False for periodo in PERIODI_ORDINATI}

        for encounter in self.manager.get_current_day_encounters():
            if not self.manager.encounter_is_visible(encounter):
                continue

            card = self.card_cache.get(encounter.row_id)
            if card is None:
                continue

            card.grid()
            visible_count += 1

            if encounter.periodo in PERIODI_ORDINATI:
                period_has_visible[encounter.periodo] = True

        for periodo, header in self.period_headers.items():
            should_show_header = (
                self.manager.periodo_corrente == PERIODO_TUTTI
                and period_has_visible.get(periodo, False)
            )
            if should_show_header:
                header.grid()
            else:
                header.grid_remove()

        if visible_count == 0:
            self.show_message_card(
                "Nessuna Encounter",
                "Non ci sono Encounter per questo giorno, periodo, luogo e ending.",
            )

        self.status_label.configure(
            text=(
                f"Mostrate {visible_count} / {len(self.manager.get_current_day_encounters())} encounter del giorno — "
                f"Periodo: {self.manager.periodo_corrente} — "
                f"Luogo: {self.manager.luogo_corrente} — "
                f"Ending: {self.manager.ending_corrente}"
            )
        )

    def hide_all_cached_widgets(self):
        for card in self.card_cache.values():
            card.grid_remove()

        for header in self.period_headers.values():
            header.grid_remove()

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
