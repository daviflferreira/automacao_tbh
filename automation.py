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
        
def clicar_botao(template_path: str) -> bool:
    try:
        location = pyautogui.locateOnScreen(
            template_path,
            confidence=config.MATH_IMAGEM,
        )
    except pyautogui.ImageNotFoundException:
        logging.warning(f"Botão não encontrado na tela: {template_path}")
        return False
    
    pyautogui.click(location)
    time.sleep(config.DELAY_CLICKS)
    return True

def executar_ciclo():
    logging.info("=== Iniciando ciclo de guardar itens ===")
    sucesso_total = 0
    
    for numero_pagina in range(1, config.TOTAL_PAGINAS + 1):
        template_pagina = str(config.TEMPLATES_DIR / f"page_{numero_pagina}.png")
        template_guardar = str(config.TEMPLATES_DIR / "guardar_tudo.png")
        
        logging.info(f"Página {numero_pagina}: clicando na aba...")
        aba_clicada = clicar_botao(template_pagina)
        
        if not aba_clicada:
            logging.warning(f"Página {numero_pagina}: aba não encontada, pulando.")
            continue
        
        logging.info(f"Página {numero_pagina}: clicando em guardar tudo...")
        guardou = clicar_botao(template_guardar)
        time.sleep(config.DELAY_APOS_GUARDAR)
        
        if guardou:
            sucesso_total += 1
            logging.info(f"Página {numero_pagina}: itens guardados")
        else:
            logging.warning(f"Página {numero_pagina}: botão guardar tudo não encontrado")
            
    logging.info(f"=== Ciclo finalizado: {sucesso_total}/{config.TOTAL_PAGINAS} páginas guardadas ===")