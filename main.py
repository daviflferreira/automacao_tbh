import schedule
import time
import logging
import config

from automation import setup_logging, executar_ciclo

def main():
    setup_logging()
    logging.info("TBH Automação iniciada")
    logging.info(f"Ciclos a cada {config.INTERVALO_HORAS}h. Mova o mouse pro canto superior esquerdo para parar.")
    
    executar_ciclo()
    schedule.every(config.INTERVALO_HORAS).hours.do(executar_ciclo)
    
    while True:
        schedule.run_pending()
        time.sleep(60)
        
if __name__ == "__main__":
    main()