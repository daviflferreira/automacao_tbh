"""
Utilitário para capturar os templates dos botões do TBH.
Rode uma vez antes de usar a automação:
  python capture_template.py
"""

import pyautogui
import config

TAMANHOS = {
    "guardar_tudo": (230, 70),
    "page": (60, 60)
}

def capturar_template(nome: str):
    largura, altura =  TAMANHOS["guardar_tudo"] if nome == "guardar_tudo" else TAMANHOS["page"]
    
    if nome.startswith("page_"):
        print(f"\n ^ Antes de capturar '{nome}': clique em OUTRA aba no jogo primeiro!")
        print(f" A aba {nome[-1]} deve estar INATIVA (tom mais escuro numero menor quadrado menor).")
    print(f"\n-> Posicione o mouse sobre '{nome}' e pressione Enter...")
    input()
    
    x, y = pyautogui.position()
    regiao = (
        x - largura // 2,
        y - altura // 2,
        largura,
        altura
    )
    
    screenshot = pyautogui.screenshot(region=regiao)
    caminho = config.TEMPLATES_DIR / f"{nome}.png"
    screenshot.save(caminho)
    print(f"Salvo: {caminho} ({largura}x{altura}px)")
    
if __name__ == "__main__":
    config.TEMPLATES_DIR.mkdir(exist_ok=True)
    
    print("=== Captura de Templates TBH ===")
    print("IMPORTANTE: deixe o jogo visível na tela durante toda captura (clique na opção 'Sempre no topo' localizada na parte superior).\n")
    
    capturar_template("guardar_tudo")
    
    for i in range(1, config.TOTAL_PAGINAS + 1):
        capturar_template(f"page_{i}")
        
    print("\n Todos os templates capturados!")