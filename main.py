import re
def limpeza_simples_texto(texto):
    texto = texto.strip()
    texto = texto.lower()
    texto = re.sub(r'[0-9]', "", texto)
    return texto
texto_bruto = " Análise de Dados 2025: O Guia Definitivo 101  "
resultado = limpeza_simples_texto(texto_bruto)
print(f"Texto Original: '{texto_bruto}'")
print(f"Texto Limpo:    '{resultado}'")