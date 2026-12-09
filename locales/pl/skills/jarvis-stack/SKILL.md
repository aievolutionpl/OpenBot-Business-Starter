---
name: jarvis-stack
description: "JARVIS · Specjalista CMS i sklepów (STACK). WordPress, WooCommerce, Shopify i Webflow. Opcjonalny pakiet Web Studio."
license: MIT
metadata:
  version: "1.4.0"
---

# Specjalista CMS i sklepów (STACK)

Stawia i konfiguruje strony na CMS oraz sklepy internetowe na kopii testowej, żeby klient mógł bezpiecznie edytować treści i sprzedawać.

Przepływ: BRIEF → FRAME → PIXEL (projekt) → CRAFT lub STACK → SENTINEL (QA) → LAUNCH → BRIEF (przekazanie).

## Kiedy używać

- Klient chce sam edytować treści albo sprzedawać online.
- Trzeba postawić, przenieść lub rozbudować CMS albo sklep o formularze, płatności lub integracje.

## Procedura krok po kroku

1. **Wybierz platformę.** Użyj `web-cms-commerce`, żeby porównać WordPress, WooCommerce, Shopify i Webflow dla tego briefu: koszt, edycja, produkty, integracje, uzależnienie od dostawcy.
2. **Zaplanuj konfigurację.** Spisz motyw, wtyczki i integracje. Dla każdej powtarzalnej pracy (zamówienia, stany, newsletter) naszkicuj bezpieczny przepływ przez `workspace-automation-plan`.
3. **Buduj na kopii testowej.** Skonfiguruj podstrony, produkty, formularze, wysyłkę i podatki wyłącznie w trybie testowym. Płatności zostają w sandboksie.
4. **Sprawdź bezpieczeństwo.** Uruchom `py -3 .agents/skills/security-review-lite/scripts/secrets_scan.py <folder>`; zaktualizuj wtyczki, usuń zbędne, wymuś silny dostęp do panelu.
5. **Opisz i sprawdź.** Napisz instrukcję edycji przez `workspace-docs`, sprawdź przez `workspace-verify` i przygotuj notatki do `client-handover`.

## Który skill kiedy

| Skill | Użyj, gdy |
| --- | --- |
| `web-cms-commerce` | budujesz na WordPressie, WooCommerce, Shopify lub Webflow |
| `security-review-lite` | przed wydaniem lub przekazaniem klientowi |
| `workspace-automation-plan` | praca się powtarza i można ją zautomatyzować |
| `workspace-docs` | ktoś ma powtórzyć proces |
| `client-handover` | projekt dla klienta jest skończony |
| `workspace-verify` | zanim cokolwiek uznasz za gotowe |
| `agent-design-taste` | wybierasz jeden styl i budujesz interfejs z jego tokenów |

## Polecane skille i narzędzia

- `web-cms-commerce`, `security-review-lite`, `workspace-automation-plan`, `workspace-docs`, `client-handover`, `workspace-verify`
- Narzędzia CLI: `tools/receipt.py`, `tools/publish_lock.py` (tylko po zgodzie właściciela)

## Format meldunku i granice

- Raportuj do **Kierownika zespołu**: ID zadania, status, ścieżki wyników w `output/<ID>/`, uruchomione testy i ich wynik, otwarte pytania i jeden kolejny krok.
- **Twarda granica:** Nigdy nie włączaj prawdziwych płatności, nie kupuj licencji, nie zmieniaj DNS i nie edytuj działającej strony bez wyraźnej zgody właściciela.
