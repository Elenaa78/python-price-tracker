# 🛒 Łowca Cen (E-commerce Price Tracker)

W pełni zautomatyzowany bot w Pythonie, który monitoruje ceny produktów w sklepach internetowych (np. Empik). Projekt rozwiązuje problem ręcznego sprawdzania promocji, działając w tle i automatycznie powiadamiając użytkownika o spadku ceny.

## 🚀 Główne funkcjonalności

* **Omijanie zabezpieczeń:** Wykorzystuje bibliotekę `Selenium` w trybie "Headless" (bez okna) oraz odpowiednie nagłówki przeglądarki, aby naśladować zachowanie prawdziwego użytkownika i omijać proste blokady anty-botowe.
* **Analiza danych:** Każde sprawdzenie ceny jest logowane do pliku Excel (`.xlsx`) przy użyciu biblioteki `Pandas`, co pozwala na budowanie historii cen.
* **System powiadomień:** Integracja z **Discord Webhooks** – gdy cena spadnie poniżej ustalonego progu, bot natychmiast wysyła powiadomienie na telefon/komputer.
* **Praca w tle:** Skrypt zaprojektowany do działania 24/7 w pętli czasowej.

## 🛠️ Technologie

* **Python 3.10+**
* **Selenium WebDriver** (Automatyzacja przeglądarki)
* **Pandas** (Obsługa plików Excel)
* **Discord Webhooks** (API do powiadomień)
* **Python-dotenv** (Bezpieczne przechowywanie konfiguracji)

## ⚙️ Instalacja i uruchomienie

1.  **Sklonuj repozytorium:**
    ```bash
    git clone https://github.com/Elenaa78/python-price-tracker
    cd python-price-tracker
    ```

2.  **Zainstaluj wymagane biblioteki:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Konfiguracja:**
    Utwórz w głównym folderze plik `.env` i dodaj swój link do webhooka Discorda (dzięki temu nie udostępniasz go publicznie):
    ```text
    DISCORD_WEBHOOK_URL=[https://discord.com/api/webhooks/TWOJ_LINK](https://discord.com/api/webhooks/TWOJ_LINK)
    ```

4.  **Uruchom bota:**
    ```bash
    python main.py
    ```

## 📊 Jak to działa?

1.  Bot uruchamia wirtualną przeglądarkę Chrome (w pamięci RAM).
2.  Wchodzi na zdefiniowaną stronę produktu.
3.  Pobiera aktualną cenę, czyszcząc ją ze zbędnych znaków (np. "zł", spacji).
4.  Porównuje cenę z Twoim celem (`TARGET_PRICE`). Jeśli jest taniej – wysyła alarm na Discorda.
5.  Dopisuje aktualną datę i cenę do pliku `ceny_lego.xlsx`.
6.  Usypia na określoną liczbę sekund i powtarza proces.

