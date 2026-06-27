import logging
import time
from datetime import datetime, timedelta
import pyautogui
import config

pyautogui.FAILSAFE = True

def setup_logging():
    config.LOGS_DIR.mkdir(exist_ok=True)
    _remover_logs_antigos()
    
    nome_arquivo = config.LOGS_DIR / f"automacao_{datetime.now().strftime('%Y-%m-%d')}.log"
    
    logging.basicConfig(
        level=logging.INFO,
        format="[%(asctime)s] %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.FileHandler(nome_arquivo, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )
    
def _remover_logs_antigos():
    limite = datetime.now() - timedelta(days=config.LOG_DIAS)
    for arquivo in config.LOGS_DIR.glob("automacao_*.log"):
        try:
            data_str = arquivo.stem.replace("automacao_", "")
            data_arquivo = datetime.strptime(data_str, "%Y-%m-%d")
            if data_arquivo < limite:
                arquivo.unlink()
        except ValueError:
            pass