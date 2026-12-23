"""Dialog zum Anzeigen der Benutzeranleitung mit Word-Export-Funktion."""

import os
import re
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QTextBrowser,
    QPushButton, QFileDialog, QMessageBox,
)


def _markdown_to_docx(markdown_text: str, output_path: str) -> None:
    """Konvertiert Markdown-Text in ein Word-Dokument (.docx).

    Unterstuetzte Elemente: Ueberschriften, Fettdruck, Kursiv, Listen,
    Tabellen, Code-Bloecke und Absaetze.
    """
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT

    doc = Document()

    # Standardschrift setzen
    style = doc.styles["Normal"]
    font = style.font
    font.name = "Calibri"
    font.size = Pt(11)

    lines = markdown_text.split("\n")
    i = 0
    in_code_block = False
    code_lines: list[str] = []

    while i < len(lines):
        line = lines[i]

        # --- Code-Block Start/Ende ---
        if line.strip().startswith("```"):
            if in_code_block:
                # Code-Block beenden: Inhalt als formatierten Absatz einfuegen
                code_text = "\n".join(code_lines)
                p = doc.add_paragraph()
                p.style = doc.styles["Normal"]
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after = Pt(4)
                run = p.add_run(code_text)
                run.font.name = "Consolas"
                run.font.size = Pt(9)
                run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
                code_lines = []
                in_code_block = False
            else:
                in_code_block = True
                code_lines = []
            i += 1
            continue

        if in_code_block:
            code_lines.append(line)
            i += 1
            continue

        # --- HTML-Kommentar (Screenshot-Platzhalter) ueberspringen ---
        if line.strip().startswith("<!--"):
            # Einzeilige und mehrzeilige HTML-Kommentare ueberspringen
            if "-->" in line:
                i += 1
                continue
            while i < len(lines) and "-->" not in lines[i]:
                i += 1
            i += 1
            continue

        # --- Horizontale Linie ---
        if line.strip() == "---" or line.strip() == "***":
            # Leerer Absatz als visueller Trenner
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            i += 1
            continue

        # --- Ueberschriften ---
        heading_match = re.match(r"^(#{1,6})\s+(.*)", line)
        if heading_match:
            level = len(heading_match.group(1))
            text = heading_match.group(2).strip()
            # Markdown-Formatierung aus Ueberschriften entfernen
            text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
            text = re.sub(r"\*(.*?)\*", r"\1", text)
            doc.add_heading(text, level=min(level, 9))
            i += 1
            continue

        # --- Tabellen ---
        if "|" in line and line.strip().startswith("|"):
            table_lines: list[str] = []
            while i < len(lines) and "|" in lines[i] and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1

            if len(table_lines) < 2:
                # Zu wenig Zeilen fuer eine Tabelle
                for tl in table_lines:
                    doc.add_paragraph(tl.strip())
                continue

            # Trennzeile (z. B. |---|---|) erkennen und entfernen
            data_lines = []
            for tl in table_lines:
                cells = [c.strip() for c in tl.strip().strip("|").split("|")]
                # Pruefen ob es eine Trennzeile ist
                if all(re.match(r"^[-:]+$", c) for c in cells if c):
                    continue
                data_lines.append(cells)

            if not data_lines:
                continue

            num_cols = max(len(row) for row in data_lines)
            table = doc.add_table(rows=len(data_lines), cols=num_cols)
            table.style = "Table Grid"
            table.alignment = WD_TABLE_ALIGNMENT.LEFT

            for row_idx, cells in enumerate(data_lines):
                for col_idx, cell_text in enumerate(cells):
                    if col_idx < num_cols:
                        cell = table.rows[row_idx].cells[col_idx]
                        # Markdown-Fettdruck in Zellen behandeln
                        _add_formatted_text(cell.paragraphs[0], cell_text)
                        cell.paragraphs[0].paragraph_format.space_before = Pt(1)
                        cell.paragraphs[0].paragraph_format.space_after = Pt(1)

            # Erste Zeile (Header) fett machen
            if table.rows:
                for cell in table.rows[0].cells:
                    for paragraph in cell.paragraphs:
                        for run in paragraph.runs:
                            run.bold = True

            doc.add_paragraph()  # Abstand nach Tabelle
            continue

        # --- Aufzaehlungslisten ---
        list_match = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", line)
        if list_match:
            indent = len(list_match.group(1))
            marker = list_match.group(2)
            text = list_match.group(3)

            if re.match(r"\d+\.", marker):
                # Nummerierte Liste
                p = doc.add_paragraph(style="List Number")
            else:
                # Aufzaehlungsliste
                p = doc.add_paragraph(style="List Bullet")

            if indent > 0:
                p.paragraph_format.left_indent = Inches(0.25 * (indent // 2 + 1))

            _add_formatted_text(p, text)
            i += 1
            continue

        # --- Blockquote ---
        if line.strip().startswith(">"):
            text = re.sub(r"^>\s*", "", line.strip())
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.4)
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            _add_formatted_text(p, text)
            # Kursiv fuer Blockquotes
            for run in p.runs:
                run.italic = True
            i += 1
            continue

        # --- Leere Zeilen ---
        if not line.strip():
            i += 1
            continue

        # --- Normaler Absatz ---
        p = doc.add_paragraph()
        _add_formatted_text(p, line.strip())
        i += 1

    doc.save(output_path)


def _add_formatted_text(paragraph, text: str) -> None:
    """Fuegt Text mit Markdown-Formatierung (fett, kursiv, Code) in einen Absatz ein."""
    from docx.shared import Pt, RGBColor

    # Muster: **fett**, *kursiv*, `code`
    pattern = re.compile(r"(\*\*(.+?)\*\*|\*(.+?)\*|`(.+?)`|([^*`]+))")
    for match in pattern.finditer(text):
        if match.group(2):
            # Fettdruck
            run = paragraph.add_run(match.group(2))
            run.bold = True
        elif match.group(3):
            # Kursiv
            run = paragraph.add_run(match.group(3))
            run.italic = True
        elif match.group(4):
            # Inline-Code
            run = paragraph.add_run(match.group(4))
            run.font.name = "Consolas"
            run.font.size = Pt(9)
            run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        elif match.group(5):
            # Normaler Text
            paragraph.add_run(match.group(5))


class HelpDialog(QDialog):
    """Dialog zur Anzeige der Benutzeranleitung mit Word-Export."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Benutzeranleitung")
        self.resize(800, 600)

        layout = QVBoxLayout(self)

        self.text_browser = QTextBrowser(self)
        self.text_browser.setOpenExternalLinks(True)
        self.text_browser.setStyleSheet("""
            QTextBrowser {
                font-family: 'Segoe UI', sans-serif;
                font-size: 13px;
                line-height: 1.5;
                padding: 12px;
            }
        """)

        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        self._docs_dir = os.path.join(base_dir, "docs")
        self._manual_path = os.path.join(self._docs_dir, "USER_MANUAL.md")

        self.text_browser.setSearchPaths([self._docs_dir])

        if os.path.exists(self._manual_path):
            with open(self._manual_path, "r", encoding="utf-8") as f:
                self._markdown_content = f.read()
            self.text_browser.setMarkdown(self._markdown_content)
        else:
            self._markdown_content = ""
            self.text_browser.setHtml(
                "<h2>Fehler</h2>"
                "<p>Die Benutzeranleitung konnte nicht gefunden werden.</p>"
            )

        layout.addWidget(self.text_browser)

        # Button-Leiste
        btn_layout = QHBoxLayout()

        self._docx_btn = QPushButton("Als Word herunterladen")
        self._docx_btn.setToolTip(
            "Benutzeranleitung als Word-Dokument (.docx) speichern"
        )
        self._docx_btn.setStyleSheet(
            "QPushButton { background: #3498db; color: white; border-radius: 6px;"
            "  padding: 7px 14px; font-size: 13px; }"
            "QPushButton:hover { background: #2980b9; }"
            "QPushButton:disabled { background: #ccc; color: #888; }"
        )
        self._docx_btn.clicked.connect(self._export_docx)
        # Deaktivieren, wenn keine Markdown-Inhalte vorhanden
        self._docx_btn.setEnabled(bool(self._markdown_content))

        close_btn = QPushButton("Schliessen")
        close_btn.setStyleSheet(
            "QPushButton { background: #34495e; color: white; border-radius: 6px;"
            "  padding: 7px 14px; font-size: 13px; }"
            "QPushButton:hover { background: #2c3e50; }"
        )
        close_btn.clicked.connect(self.accept)

        btn_layout.addWidget(self._docx_btn)
        btn_layout.addStretch()
        btn_layout.addWidget(close_btn)

        layout.addLayout(btn_layout)

    def _export_docx(self) -> None:
        """Exportiert die Benutzeranleitung als Word-Dokument."""
        if not self._markdown_content:
            QMessageBox.warning(
                self,
                "Fehler",
                "Keine Anleitung zum Exportieren vorhanden.",
            )
            return

        # python-docx verfuegbar?
        try:
            import docx  # noqa: F401
        except ImportError:
            QMessageBox.warning(
                self,
                "Paket fehlt",
                "Das Paket 'python-docx' ist nicht installiert.\n\n"
                "Installieren Sie es mit:\n"
                "  pip install python-docx",
            )
            return

        # Speichern-Dialog oeffnen
        default_name = "PicOptimizer_Benutzeranleitung.docx"
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Benutzeranleitung als Word speichern",
            default_name,
            "Word-Dokument (*.docx)",
        )
        if not file_path:
            return  # Abgebrochen

        try:
            _markdown_to_docx(self._markdown_content, file_path)
            QMessageBox.information(
                self,
                "Export erfolgreich",
                f"Die Benutzeranleitung wurde gespeichert:\n{file_path}",
            )
        except Exception as e:
            QMessageBox.critical(
                self,
                "Export fehlgeschlagen",
                f"Beim Exportieren ist ein Fehler aufgetreten:\n{e}",
            )
