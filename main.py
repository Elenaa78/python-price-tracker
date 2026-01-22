from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
from datetime import datetime
import pandas as pd
import os
import requests
from dotenv import load_dotenv

load_dotenv()

url = "https://www.empik.com/lego-avatar-klocki-odkrycie-ilu-75575-lego,p1350014169,zabawki-p"
plik_excel = "ceny_lego.xlsx"
cena_docelowa = 100
WEBKOOK_URL = os.getenv("WEBHOOK_URL")

def powiadomienie_discord(cena):
    wiadomosc = {
        "content": f"🚨 **ALARM CENOWY!** 🚨\nLEGO Avatar jest taniej!\n💰 Cena: **{cena} zł**\n🔗 Kup tutaj: {url}"
    }

    try:
        requests.post(WEBKOOK_URL, json=wiadomosc)
    except Exception as e:
        print(f"Błąd wysyłania na Discord: {e}")


def sprawdz_cene_selenium():
    options = webdriver.ChromeOptions()
    options.add_argument("--log-level=3")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    try:
        driver.get(url)
        time.sleep(4)

        price_element = driver.find_element(By.CSS_SELECTOR, 'span[data-ta="price"]')
        
        if price_element:
            tekst_ceny = price_element.text
            czysta_cena = tekst_ceny.replace(" zł", "").replace(",",".").replace(" ","").replace("&nbsp","")
            cena = float(czysta_cena)
            print(f"Aktualna cena produktu: {cena}")

            if cena < cena_docelowa:
                powiadomienie_discord(cena)
            else:
                print("Cena za wysoka")

            czas = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            dane = {
                "Data": czas,
                "Produkt": ["Lego Avatar"],
                "Cena": cena
            }
            df = pd.DataFrame(dane)

            if os.path.exists(plik_excel):
                stary_df = pd.read_excel(plik_excel)
                nowy_df = pd.concat([stary_df, df], ignore_index=True)
                nowy_df.to_excel(plik_excel, index=False)
            else:
                df.to_excel(plik_excel, index=False)

        else:
            print("Nie znaleziono ceny")
            
    except Exception as e:
        print(f"Wystąpił błąd: {e}")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    while True:
        sekundy_czekania = 3600 
        time.sleep(sekundy_czekania)
        sprawdz_cene_selenium()