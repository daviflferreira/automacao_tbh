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