import re
import random
import unicodedata

class DataSanitizer:
    @staticmethod
    def normalize_text(text):
        """Normaliza texto Unicode, elimina acentos y caracteres especiales."""
        if not text:
            return ""
        # Normaliza formas de compatibilidad (NFKC)
        text = unicodedata.normalize('NFKC', str(text))
        # Elimina acentos (NFD descompone caracteres)
        text = "".join([c for c in unicodedata.normalize('NFD', text) 
                        if unicodedata.category(c) != 'Mn'])
        # Elimina todo lo que no sea letras o espacios
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        return " ".join(text.split()).upper()

    @staticmethod
    def validate_nip(nip):
        """Asegura un NIP numérico de 4 dígitos."""
        nip = re.sub(r'\D', '', str(nip))
        return nip.zfill(4)[:4]

    @staticmethod
    def validate_phone(contact):
        """Asegura un número de 10 dígitos, autocompletando si es necesario."""
        contact = re.sub(r'\D', '', str(contact))
        if len(contact) < 10:
            contact += ''.join(str(random.randint(0, 9)) for _ in range(10 - len(contact)))
        return contact[:10]

    @staticmethod
    def extract_sim_suffix(sim):
        """Extrae los dígitos relevantes de la SIM tras el prefijo Bait."""
        pattern = r"895214(\d+)"
        match = re.search(pattern, str(sim))
        return match.group(1) if match else ""