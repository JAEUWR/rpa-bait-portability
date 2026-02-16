import os
import time
import gspread
from dotenv import load_dotenv
from oauth2client.service_account import ServiceAccountCredentials
from colorama import Fore, init
from bait_engine import BaitBot

init(autoreset=True)
load_dotenv()

def connect_to_sheets():
    scope = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']
    creds = ServiceAccountCredentials.from_json_keyfile_name(os.getenv('GOOGLE_CREDS_PATH'), scope)
    client = gspread.authorize(creds)
    spreadsheet = client.open(os.getenv('SPREADSHEET_NAME'))
    return spreadsheet.worksheet(os.getenv('WORKSHEET_NAME'))

def main():
    print(Fore.CYAN + "[INFO] Iniciando sistema de portabilidad Bait...")
    
    bot = BaitBot(
        brave_path=os.getenv('BRAVE_PATH'),
        url=os.getenv('BAIT_URL'),
        contact_email=os.getenv('CONTACT_EMAIL')
    )
    
    bot.start()

    try:
        while True:
            sheet = connect_to_sheets()
            data = sheet.get_all_records()
            
            # Marcar filas pendientes
            for index, row in enumerate(data, start=2):
                folio_val = str(row.get("FOLIO", "")).strip()
                
                # Criterio: Sin folio y con datos obligatorios completos
                if not folio_val and all(row.get(f) for f in ["NUMERO", "IMEI", "NIP", "ICCD"]):
                    sheet.update_cell(index, 14, "En Cola")
                    print(Fore.YELLOW + f"[INFO] Fila {index} marcada en cola.")

            # Procesar filas en cola
            for index, row in enumerate(data, start=2):
                if str(row.get("FOLIO", "")).startswith("En Cola"):
                    print(Fore.CYAN + f"[INFO] Procesando DN: {row['NUMERO']}...")
                    sheet.update_cell(index, 14, "En Proceso")
                    
                    resultado = bot.fill_portability_form(row)
                    
                    sheet.update_cell(index, 14, resultado)
                    print(Fore.GREEN + f"[SUCCESS] Resultado: {resultado}")
                    time.sleep(5)

            print(Fore.MAGENTA + "[INFO] Ciclo finalizado. Esperando 60s...")
            time.sleep(60)

    except KeyboardInterrupt:
        print(Fore.RED + "[STOP] Bot detenido por el usuario.")
    finally:
        bot.quit()

if __name__ == "__main__":
    main()