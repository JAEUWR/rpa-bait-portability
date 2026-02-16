import time
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from sanitizer import DataSanitizer

class BaitBot:
    def __init__(self, brave_path, url, contact_email):
        self.brave_path = brave_path
        self.url = url
        self.contact_email = contact_email
        self.driver = None

    def start(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.binary_location = self.brave_path
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.implicitly_wait(10)

    def _wait_for_loader(self):
        """Espera dinámica a que el cargador de Bait desaparezca."""
        try:
            WebDriverWait(self.driver, 120).until_not(
                EC.presence_of_element_located((By.XPATH, "//img[contains(@src, 'bait-loader.gif')]"))
            )
        except:
            pass

    def fill_portability_form(self, data):
        """Llena el formulario completo y devuelve el folio de éxito o error."""
        try:
            self.driver.get(self.url)
            wait = WebDriverWait(self.driver, 30)

            # Sanitización en tiempo real
            dn = DataSanitizer.validate_phone(data.get("NUMERO", ""))
            nip = DataSanitizer.validate_nip(data.get("NIP", ""))
            sim = DataSanitizer.extract_sim_suffix(data.get("ICCD", ""))
            nombre = DataSanitizer.normalize_text(data.get("NOMBRE", ""))
            apellido = DataSanitizer.normalize_text(data.get("APELLIDO", ""))
            contacto = DataSanitizer.validate_phone(data.get("CONTACTO", ""))

            # Inserción de Datos
            wait.until(EC.presence_of_element_located((By.ID, "Número_a_portar"))).send_keys(dn)
            self.driver.find_element(By.ID, "Confirmar_número").send_keys(dn)
            self.driver.find_element(By.ID, "imei").send_keys(str(data.get("IMEI", "")))
            
            self._wait_for_loader()
            
            self.driver.find_element(By.ID, "nip").send_keys(nip)
            self.driver.find_element(By.ID, "Identifica_en_tu_tarjeta_SIM_Bait_los_dígitos_que_deberás_ingresar").send_keys(sim)
            
            self._wait_for_loader()
            
            self.driver.find_element(By.ID, "Nombre(s)").send_keys(nombre)
            self.driver.find_element(By.ID, "Apellido(s)").send_keys(apellido)
            self.driver.find_element(By.ID, "Número_de_contacto").send_keys(contacto)
            
            time.sleep(2)
            self.driver.find_element(By.ID, "E-mail_de_contacto").send_keys(self.contact_email)
            
            # Confirmación y Envío
            wait.until(EC.element_to_be_clickable((By.ID, "Confirmacion"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit' and contains(text(),'ENVIAR DATOS')]"))).click()
            
            return self._extract_result_folio()

        except Exception as e:
            return f"Error: {str(e)[:50]}"

    def _extract_result_folio(self):
        """Busca el mensaje de confirmación y extrae el número de folio."""
        try:
            alert_text = WebDriverWait(self.driver, 80).until(
                EC.presence_of_element_located((By.CLASS_NAME, "alert-mensaje"))
            ).text
            
            match = re.search(r"folio (\d+)", alert_text)
            return match.group(1) if match else f"Fallido: {alert_text[:30]}"
        except:
            return "Error: Timeout esperando folio"

    def quit(self):
        if self.driver:
            self.driver.quit()