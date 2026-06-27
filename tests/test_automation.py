import logging
from datetime import datetime, timedelta
from unittest.mock import patch, MagicMock
import pytest

def test_setup_logging_cria_pasta_de_log(tmp_path):
    with patch("config.LOGS_DIR", tmp_path / "logs_teste"):
        from automation import setup_logging
        setup_logging()
        assert (tmp_path / "logs_teste").exists()
        
def test_setup_logging_remove_logs_antigos(tmp_path):
    log_antigo = tmp_path / "automacao_2026-05-06.log"
    log_antigo.write_text("log antigo")
    
    with patch("config.LOGS_DIR", tmp_path):
        from automation import _remover_logs_antigos
        _remover_logs_antigos()
        assert not log_antigo.exists()
        
def test_setup_logging_mantem_logs_recentes(tmp_path):
    hoje = datetime.now().strftime("%Y-%m-%d")
    log_recente = tmp_path / f"automacao_{hoje}.log"
    log_recente.write_text("log de hoje")
    
    with patch("config.LOGS_DIR", tmp_path):
        from automation import _remover_logs_antigos
        _remover_logs_antigos()
        assert log_recente.exists()
        
def test_clicar_botao_retorna_false_quando_nao_encontrado(caplog):
    with patch("pyautogui.locateOnScreen", return_value=None), \
         patch("time.sleep"):
        from automation import clicar_botao
        with caplog.at_level(logging.WARNING):
            resultado = clicar_botao("templates/qualquer.png")
            
        assert resultado is False
        assert "não encontrado" in caplog.text.lower()
        
def test_clicar_botao_retorna_true_e_clica_quando_encontrado():
    mock_location = MagicMock()
    
    with patch("pyautogui.locateOnScreen", return_value=mock_location), \
         patch("pyautogui.click") as mock_click, \
         patch("time.sleep"):
        from automation import clicar_botao
        resultado = clicar_botao("templates/qualquer.png")
        
        assert resultado is True
        mock_click.assert_called_once_with(mock_location)
        
def test_executar_ciclo_tenta_todas_as_paginas():
    chamadas_pagina = []
    chamadas_guardar = []
    
    def mock_clicar(template_path):
        if "page_" in template_path:
            chamadas_pagina.append(template_path)
        elif "guardar_tudo" in template_path:
            chamadas_guardar.append(template_path)
        return True
    
    with patch("automation.clicar_botao", side_effect=mock_clicar), \
         patch("time.sleep"):
            from automation import executar_ciclo
            executar_ciclo()
            
            assert len(chamadas_pagina) == 7
            assert len(chamadas_guardar) == 7
            
def test_executar_ciclo_continua_mesmo_com_falha_em_pagina():
    chamadas_guardar = []
    
    def mock_clicar (template_path):
        if "page_3" in template_path:
                return False
        if "guardar_tudo" in template_path:
            chamadas_guardar.append(template_path)
        return True
    
    with patch("automation.clicar_botao", side_effect=mock_clicar), \
         patch("time.sleep"):
        from automation import executar_ciclo
        executar_ciclo()
        
        assert len(chamadas_guardar) == 6
                
                