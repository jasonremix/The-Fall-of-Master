# THE FALL OF MASTER – Gameplay Reveal Trailer (Produktionspaket)

Länge 120 s · 16:9 · Ziel 4K/60 fps · Englischer Voice-over mit deutschen Untertiteln · Unreal Engine 5

## Inhalt

| Datei | Zweck |
|---|---|
| `shotlist.md` | Shotliste mit 51 Einstellungen in 8 Szenen: Timecodes, Typ (Gameplay/Cinematic/Titel), Kamera, Einblendungen, Sound, VO, Prompts für Unreal-Capture oder KI-Video, Feature-Freigabe-Checkliste, Charakter-Bibel |
| `subtitles/de.srt` | Deutsche Untertitel (zum Voice-over getimt) |
| `subtitles/en.srt` | Englisches Voice-over-Skript als SRT (Sprecheraufnahme / TTS) |
| `reference/` | Konzeptbogen: Ritter (Spielercharakter) und Hauptcast |
| `tools/storyboard.py` | **Einzige Quelle**: Shots, Texte, VO, Prompts. Hier ändern. |
| `tools/build.py` | Erzeugt Shotliste, SRTs und das Animatic |
| `tools/crops.py` | Benannte Bildausschnitte aus den Konzeptbögen |

## Animatic bauen

```bash
pip install pillow numpy          # ffmpeg muss installiert sein
python3 trailer/tools/build.py --fonts <Ordner mit Cinzel + Cormorant Garamond>
python3 trailer/tools/build.py --docs-only            # nur Shotliste + Untertitel
python3 trailer/tools/build.py --from 45 --to 60      # Vorschau eines Abschnitts
```

Ergebnis: `trailer/build/animatic_1080p.mp4` (120 s, 1080p30, Temp-Score). Fonts: Cinzel und
Cormorant Garamond (SIL OFL, z. B. über Google Fonts oder `npm pack @fontsource/cinzel`). Fehlen sie,
wird auf DejaVu/Liberation ausgewichen.

## Was das Animatic ist und was nicht

Das Animatic ist ein **Timing- und Schnittentwurf**: Kamerafahrten über die Konzeptbögen, Storyboard-Karten
für Einstellungen ohne Konzeptkunst (Landschaften, Kämpfe, VHAROK), Titel, Gameplay-Einblendungen,
Untertitel und ein synthetischer Platzhalter-Score. Jedes Bild trägt den Hinweis
**„CONCEPT VISUALIZATION · NOT IN-GAME FOOTAGE“**, wie im Briefing verlangt (Abschnitt 4).

Für den finalen Trailer wird jede Einstellung ersetzt durch:

1. **Gameplay-Shots** (87 s = 72,5 %): echte Aufnahmen aus dem spielbaren Build (Unreal Sequencer / Take
   Recorder, 4K60). Die Prompts in `shotlist.md` beschreiben Bildaufbau und Ablauf.
2. **Cinematic-Shots** (19,5 s): In-Engine-Cinematics.
3. **Titel** (13,5 s): Logo- und Textanimationen.

Werden für einzelne Einstellungen KI-generierte Videos verwendet, sind sie **kein Gameplay** und müssen im
Trailer als Konzeptvisualisierung gekennzeichnet bleiben. Dann sinkt der Gameplay-Anteil entsprechend.

## Vor der Veröffentlichung

- [ ] Jede Gameplay-Einblendung (Checkliste in `shotlist.md`) existiert im Spiel, sonst entfernen
- [ ] VHAROK-Designbogen festlegen (noch keine Konzeptkunst), danach alle Drachen-Shots aus einem Modell
- [ ] Lizenzierte Musik (Orchester/Chor) statt Temp-Score
- [ ] Voice-over aufnehmen: Erzähler, Elira, König Aldric
- [ ] Plattform-Hinweise erst nach Absprache mit Sony/Microsoft veröffentlichen (Logo-/Markenrichtlinien)
