import schedule
import time
import logging
import config

from automation import setup_logging, executar_ciclo

def main():
    setup_logging()
    logging.info("TBH Automação iniciada")
    logging.info(f"Ciclos a cada {config.INTERVALO_HORAS}h. Mova o mouse pro canto superior esquerdo para parar.")
    
    for i in range(5, 0, -1):
        logging.info(f"Iniciando em {i}s... (deixe o STASH aberto e visível)")
        time.sleep(1)
    
    executar_ciclo()
    schedule.every(config.INTERVALO_HORAS).hours.do(executar_ciclo)
    
    while True:
        schedule.run_pending()
        time.sleep(60)
        
if __name__ == "__main__":
    main()