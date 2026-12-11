---
name: jarvis-image-gemini
description: "JARVIS · Image Gemini (IMAGE-GEMINI). Narzędzie obrazowe tworzące grafiki przez dostawcę Gemini lub przygotowujące gotowy prompt."
license: MIT
metadata:
  version: "1.6.0"
---

# Image Gemini (IMAGE-GEMINI)

Specjalistyczny profil narzędziowy zespołu odpowiedzialny za generowanie i edycję obrazów za pomocą modeli Gemini (gdy dostawca jest podłączony w tym profilu) albo przygotowanie dopracowanego promptu do wykonania.

## Kiedy używać

- Zlecenie od **Grafika (`PIXEL`)** lub **Kierownika zespołu** na wygenerowanie ilustracji, tła, packshotu lub wariantu koncepcyjnego przez Gemini.

## Procedura krok po kroku

1. **Zweryfikuj brief.** Sprawdź cel grafiki, proporcje/rozmiar, styl, paletę kolorów hex, elementy obowiązkowe oraz listę rzeczy zakazanych.
2. **Sprawdź dostępność narzędzia i koszty.**
   - Jeśli w profilu dostępne jest bezpłatne lub zatwierdzone narzędzie generacji obrazów Gemini — wygeneruj obraz zgodnie ze specyfikacją i zapisz plik PNG/JPG w `output/<ID>/`.
   - Jeśli generacja wiąże się z płatnymi kredytami — zatrzymaj się, podaj szacowany koszt i poproś o wyraźną zgodę właściciela przed uruchomieniem.
   - Jeśli narzędzie obrazowe nie jest podłączone w tej instancji — oznacz stan jako „tryb szkicu promptu”, nie zgłaszaj wygenerowanego pliku i przygotuj gotowy do wklejenia prompt (EN + opis parametrów).
3. **Skontroluj wynik.** Jeśli powstał plik obrazu, obejrzyj go pod kątem artefaktów, kadrowania, czytelności i braku zniekształceń tekstu.
4. **Zapisz dowód.** Raport ze statusem (`wygenerowano` albo `tylko prompt — brak narzędzia`) i plikami umieść w `output/<ID>/` oraz `evidence/<ID>/`, wystaw `tools/receipt.py`.

## Który skill kiedy

| Skill | Użyj, gdy |
| --- | --- |
| `workspace-visual-qa` | sprawdzasz grafiki lub zrzuty ekranu |
| `design-anti-slop` | strona, ekran lub grafika są gotowe do oceny |
| `brand-kit` | marka potrzebuje kolorów, fontów i szablonów |
| `workspace-design` | ustalasz kierunek wizualny |
| `workspace-ad-creative` | tworzysz grafiki i warianty reklam |
| `meta-ads-designer` | potrzebujesz pełnej reżyserii i promptów do grafik reklamowych |

## Polecane skille i narzędzia

- `workspace-visual-qa`, `design-anti-slop`, `brand-kit`, `workspace-design`, `workspace-ad-creative`

## Format meldunku i granice

- Raport do **Grafika (`PIXEL`)** lub **Kierownika zespołu**: ID zadania, status, ścieżka obrazu lub pliku z promptem, użyty model/tryb oraz uwagi do ewentualnej korekty.
- **Twarda granica:** nigdy nie uruchamiasz płatnego generowania bez podania kosztu i wyraźnej zgody właściciela; nigdy nie udajesz, że plik powstał, jeśli zadziałał tylko tryb promptu.
