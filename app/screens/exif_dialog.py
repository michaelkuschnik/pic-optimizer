"""Dialog zum Anzeigen und Bearbeiten von EXIF-/Metadaten."""

import os
import datetime
from pathlib import Path

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QDateEdit, QTimeEdit, QFormLayout, QGroupBox, QMessageBox,
)
from PyQt6.QtCore import Qt, QDate, QTime
from PyQt6.QtGui import QPixmap

from app.utils.image_loader import is_video


# ── EXIF-Daten auslesen ─────────────────────────────────────────────────────

def _read_image_exif(path: Path) -> dict:
    """Liest EXIF-Daten aus einem Bild (JPEG, PNG, TIFF, HEIC, RAW)."""
    info: dict = {}
    ext = path.suffix.lower()

    try:
        # HEIC registrieren
        if ext in {".heic", ".heif"}:
            from pillow_heif import register_heif_opener
            register_heif_opener()

        from PIL import Image as _Img
        from PIL.ExifTags import TAGS

        with _Img.open(path) as img:
            info["Auflösung"] = f"{img.width} × {img.height} px"
            exif = img.getexif() if hasattr(img, "getexif") else None
            if not exif:
                return info

            tag_map = {TAGS.get(k, k): v for k, v in exif.items()}

            # EXIF-Sub-IFD (enthält DateTimeOriginal, FNumber, etc.)
            sub_map = {}
            if hasattr(exif, "get_ifd"):
                exif_ifd = exif.get_ifd(0x8769)
                if exif_ifd:
                    sub_map = {TAGS.get(k, k): v for k, v in exif_ifd.items()}

            # Datum + Uhrzeit
            raw_dt = (sub_map.get("DateTimeOriginal")
                      or tag_map.get("DateTimeOriginal")
                      or tag_map.get("DateTime")
                      or "")
            if raw_dt:
                info["_datetime_raw"] = str(raw_dt)

            # Kamera
            make = str(tag_map.get("Make", "")).strip()
            model = str(tag_map.get("Model", "")).strip()
            if make or model:
                cam = f"{make} {model}".strip() if make else model
                info["Kamera"] = cam

            # Belichtung
            exp = sub_map.get("ExposureTime")
            if exp:
                if hasattr(exp, "numerator"):
                    info["Belichtung"] = f"{exp.numerator}/{exp.denominator} s"
                else:
                    info["Belichtung"] = f"{exp} s"

            # Blende
            fn = sub_map.get("FNumber")
            if fn:
                val = float(fn) if not hasattr(fn, "numerator") else fn.numerator / fn.denominator
                info["Blende"] = f"f/{val:.1f}"

            # ISO
            iso = sub_map.get("ISOSpeedRatings") or sub_map.get("PhotographicSensitivity")
            if iso:
                info["ISO"] = str(iso)

            # Brennweite
            fl = sub_map.get("FocalLength")
            if fl:
                val = float(fl) if not hasattr(fl, "numerator") else fl.numerator / fl.denominator
                info["Brennweite"] = f"{val:.0f} mm"

            # GPS
            gps_ifd = exif.get_ifd(0x8825) if hasattr(exif, "get_ifd") else {}
            if gps_ifd:
                lat = _gps_to_decimal(gps_ifd.get(2), gps_ifd.get(1))
                lon = _gps_to_decimal(gps_ifd.get(4), gps_ifd.get(3))
                if lat is not None and lon is not None:
                    info["GPS"] = f"{lat:.6f}, {lon:.6f}"

    except Exception:
        pass

    return info


def _read_video_meta(path: Path) -> dict:
    """Liest Metadaten aus einem Video via ffprobe."""
    import subprocess, json
    info: dict = {}

    try:
        result = subprocess.run(
            ["ffprobe", "-v", "quiet", "-print_format", "json",
             "-show_format", "-show_streams", str(path)],
            capture_output=True, timeout=10,
        )
        if result.returncode != 0:
            return info
        data = json.loads(result.stdout)
        fmt = data.get("format", {})
        tags = fmt.get("tags", {})

        # Datum
        raw = (tags.get("com.apple.quicktime.creationdate")
               or tags.get("creation_time")
               or tags.get("date")
               or "")
        if raw:
            info["_datetime_raw"] = raw

        # Auflösung + Codec aus erstem Video-Stream
        for s in data.get("streams", []):
            if s.get("codec_type") == "video":
                w, h = s.get("width", 0), s.get("height", 0)
                if w and h:
                    info["Auflösung"] = f"{w} × {h} px"
                codec = s.get("codec_long_name") or s.get("codec_name", "")
                if codec:
                    info["Video-Codec"] = codec
                fps_str = s.get("r_frame_rate", "")
                if "/" in fps_str:
                    num, den = fps_str.split("/")
                    if int(den) != 0:
                        info["Bildrate"] = f"{int(num) / int(den):.1f} fps"
                break

        # Audio-Codec
        for s in data.get("streams", []):
            if s.get("codec_type") == "audio":
                codec = s.get("codec_long_name") or s.get("codec_name", "")
                if codec:
                    info["Audio-Codec"] = codec
                break

        # Dauer
        dur = float(fmt.get("duration", 0))
        if dur > 0:
            m, s = divmod(int(dur), 60)
            info["Dauer"] = f"{m}:{s:02d}"

    except Exception:
        pass

    return info


def _gps_to_decimal(coords, ref) -> float | None:
    """Konvertiert GPS-Koordinaten (DMS) in Dezimalgrad."""
    if not coords or not ref:
        return None
    try:
        d = float(coords[0])
        m = float(coords[1])
        s = float(coords[2])
        dec = d + m / 60.0 + s / 3600.0
        if ref in ("S", "W"):
            dec = -dec
        return dec
    except Exception:
        return None


def _parse_datetime(raw: str) -> tuple[QDate | None, QTime | None]:
    """Parst EXIF-DateTime-String → (QDate, QTime)."""
    if not raw:
        return None, None
    # Formate: "2024:06:15 14:32:11", "2024-06-15T14:32:11.000000Z", "2024-06-15"
    raw = raw.strip().rstrip("Z")
    date_part = ""
    time_part = ""

    if "T" in raw:
        parts = raw.split("T")
        date_part = parts[0]
        time_part = parts[1] if len(parts) > 1 else ""
    elif " " in raw:
        parts = raw.split(" ", 1)
        date_part = parts[0]
        time_part = parts[1] if len(parts) > 1 else ""
    else:
        date_part = raw

    # Datum parsen
    qdate = None
    sep = ":" if ":" in date_part else "-"
    dp = date_part.split(sep)
    if len(dp) == 3 and all(p.isdigit() for p in dp):
        qdate = QDate(int(dp[0]), int(dp[1]), int(dp[2]))

    # Zeit parsen
    qtime = None
    if time_part:
        # "14:32:11" oder "14:32:11.000000"
        time_clean = time_part.split(".")[0]
        tp = time_clean.split(":")
        if len(tp) >= 2:
            h, m = int(tp[0]), int(tp[1])
            s = int(tp[2]) if len(tp) >= 3 else 0
            qtime = QTime(h, m, s)

    return qdate, qtime


# ── EXIF-Datum schreiben ─────────────────────────────────────────────────────

def _write_image_datetime(path: Path, qdate: QDate, qtime: QTime):
    """Schreibt DateTimeOriginal in die EXIF-Daten eines Bildes."""
    from PIL import Image as _Img

    ext = path.suffix.lower()
    if ext in {".heic", ".heif"}:
        from pillow_heif import register_heif_opener
        register_heif_opener()

    dt_str = f"{qdate.year()}:{qdate.month():02d}:{qdate.day():02d} {qtime.hour():02d}:{qtime.minute():02d}:{qtime.second():02d}"

    with _Img.open(path) as img:
        exif = img.getexif()

        # DateTimeOriginal in EXIF-Sub-IFD (Tag 36867 = 0x9003)
        exif_ifd = exif.get_ifd(0x8769) if hasattr(exif, "get_ifd") else {}
        exif_ifd[0x9003] = dt_str  # DateTimeOriginal
        exif_ifd[0x9004] = dt_str  # DateTimeDigitized

        # DateTime im Haupt-IFD (Tag 306 = 0x0132)
        exif[0x0132] = dt_str

        # Sub-IFD zurückschreiben
        if hasattr(exif, "get_ifd"):
            exif[0x8769] = exif_ifd

        exif_bytes = exif.tobytes()

        # Bild mit neuen EXIF-Daten speichern
        save_kwargs = {"exif": exif_bytes}
        if ext in (".jpg", ".jpeg"):
            img.save(str(path), "JPEG", quality=95, optimize=True, **save_kwargs)
        elif ext == ".png":
            img.save(str(path), "PNG", optimize=True, **save_kwargs)
        elif ext == ".webp":
            img.save(str(path), "WEBP", quality=90, **save_kwargs)
        elif ext in (".tif", ".tiff"):
            img.save(str(path), "TIFF", **save_kwargs)
        else:
            img.save(str(path), **save_kwargs)

    # Dateisystem-Timestamp ebenfalls setzen
    dt_obj = datetime.datetime(qdate.year(), qdate.month(), qdate.day(),
                               qtime.hour(), qtime.minute(), qtime.second())
    ts = dt_obj.timestamp()
    os.utime(str(path), (ts, ts))


def _write_video_datetime(path: Path, qdate: QDate, qtime: QTime):
    """Setzt den Dateisystem-Timestamp eines Videos (Container-Metadaten bleiben unverändert)."""
    dt_obj = datetime.datetime(qdate.year(), qdate.month(), qdate.day(),
                               qtime.hour(), qtime.minute(), qtime.second())
    ts = dt_obj.timestamp()
    os.utime(str(path), (ts, ts))


# ── Dialog ───────────────────────────────────────────────────────────────────

class ExifDialog(QDialog):
    """Dialog zum Anzeigen von Metadaten und Bearbeiten von Aufnahmedatum/-zeit."""

    def __init__(self, file_path: str, parent=None):
        super().__init__(parent)
        self._path = Path(file_path)
        self._is_video = is_video(file_path)
        self._changed = False

        self.setWindowTitle("Eigenschaften")
        self.setMinimumWidth(420)
        self._build_ui()

    @property
    def changed(self) -> bool:
        return self._changed

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(12)

        # ── Vorschau + Dateiname ─────────────────────────────────────────────
        top = QHBoxLayout()
        thumb = QLabel()
        thumb.setFixedSize(80, 80)
        thumb.setStyleSheet("background: #eee; border: 1px solid #ccc; border-radius: 4px;")
        try:
            if self._is_video:
                # Video-Thumbnail via ffmpeg
                import subprocess, tempfile
                tmp = tempfile.NamedTemporaryFile(suffix=".jpg", delete=False)
                tmp.close()
                subprocess.run(
                    ["ffmpeg", "-y", "-ss", "0.5", "-i", str(self._path),
                     "-vframes", "1", "-q:v", "4", tmp.name],
                    capture_output=True, timeout=10)
                px = QPixmap(tmp.name)
                os.unlink(tmp.name)
            else:
                px = QPixmap(str(self._path))
            if not px.isNull():
                thumb.setPixmap(px.scaled(80, 80,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation))
        except Exception:
            pass

        name_lbl = QLabel(self._path.name)
        name_lbl.setStyleSheet("font-size: 14px; font-weight: bold;")
        name_lbl.setWordWrap(True)

        size_mb = self._path.stat().st_size / (1024 * 1024)
        size_lbl = QLabel(f"{size_mb:.1f} MB")
        size_lbl.setStyleSheet("color: #7f8c8d; font-size: 12px;")

        name_col = QVBoxLayout()
        name_col.addWidget(name_lbl)
        name_col.addWidget(size_lbl)
        name_col.addStretch()

        top.addWidget(thumb)
        top.addLayout(name_col, 1)
        layout.addLayout(top)

        # ── Metadaten lesen ──────────────────────────────────────────────────
        if self._is_video:
            meta = _read_video_meta(self._path)
        else:
            meta = _read_image_exif(self._path)

        raw_dt = meta.pop("_datetime_raw", "")
        qdate, qtime = _parse_datetime(raw_dt)

        # Fallback auf Datei-Timestamp
        if qdate is None:
            stat = self._path.stat()
            dt = datetime.datetime.fromtimestamp(stat.st_mtime)
            qdate = QDate(dt.year, dt.month, dt.day)
            qtime = QTime(dt.hour, dt.minute, dt.second)
        if qtime is None:
            qtime = QTime(0, 0, 0)

        # ── Datum/Zeit editierbar ────────────────────────────────────────────
        dt_group = QGroupBox("Aufnahmedatum / -zeit")
        dt_layout = QFormLayout(dt_group)

        self._date_edit = QDateEdit(qdate)
        self._date_edit.setCalendarPopup(True)
        self._date_edit.setDisplayFormat("dd.MM.yyyy")
        self._date_edit.setStyleSheet("font-size: 13px; padding: 2px 6px;")

        self._time_edit = QTimeEdit(qtime)
        self._time_edit.setDisplayFormat("HH:mm:ss")
        self._time_edit.setStyleSheet("font-size: 13px; padding: 2px 6px;")

        dt_layout.addRow("Datum:", self._date_edit)
        dt_layout.addRow("Uhrzeit:", self._time_edit)
        layout.addWidget(dt_group)

        # ── Weitere Metadaten (read-only) ────────────────────────────────────
        if meta:
            info_group = QGroupBox("Weitere Informationen")
            info_layout = QFormLayout(info_group)

            for key, val in meta.items():
                val_lbl = QLabel(str(val))
                val_lbl.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
                val_lbl.setStyleSheet("color: #2c3e50; font-size: 12px;")
                key_lbl = QLabel(f"{key}:")
                key_lbl.setStyleSheet("color: #7f8c8d; font-size: 12px;")
                info_layout.addRow(key_lbl, val_lbl)

            layout.addWidget(info_group)

        # ── Buttons ──────────────────────────────────────────────────────────
        btn_row = QHBoxLayout()
        btn_row.addStretch()

        cancel_btn = QPushButton("Abbrechen")
        cancel_btn.setFixedHeight(32)
        cancel_btn.clicked.connect(self.reject)
        cancel_btn.setStyleSheet(
            "QPushButton { background: #95a5a6; color: white; border-radius: 6px;"
            "  padding: 4px 16px; font-size: 13px; }"
            "QPushButton:hover { background: #7f8c8d; }"
        )

        save_btn = QPushButton("Speichern")
        save_btn.setFixedHeight(32)
        save_btn.clicked.connect(self._save)
        save_btn.setStyleSheet(
            "QPushButton { background: #27ae60; color: white; border-radius: 6px;"
            "  padding: 4px 16px; font-size: 13px; }"
            "QPushButton:hover { background: #1e8449; }"
        )

        btn_row.addWidget(cancel_btn)
        btn_row.addWidget(save_btn)
        layout.addLayout(btn_row)

        self._orig_date = qdate
        self._orig_time = qtime

    def _save(self):
        new_date = self._date_edit.date()
        new_time = self._time_edit.time()

        # Nichts geändert?
        if new_date == self._orig_date and new_time == self._orig_time:
            self.accept()
            return

        try:
            if self._is_video:
                _write_video_datetime(self._path, new_date, new_time)
            else:
                _write_image_datetime(self._path, new_date, new_time)
            self._changed = True
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, "Fehler",
                f"Datum konnte nicht gespeichert werden:\n{e}")
