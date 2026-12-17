def localizar(faixas, codigo):

    for faixa in faixas:
        if faixa["codigo"] == codigo:
            return faixa
    return None
            

    """Recebe o código exato. Devolva o registro ou None."""
    pass

def minutos_restantes(faixas):
    """O número atual do painel está errado. Corrija o cálculo."""
    # 5: considere só as faixas que ainda não tocaram (2).
#Devolva a soma dos minutos delas, ou 0 se não houver nenhuma (3).
    soma = 0
    for faixa in faixas:
        if faixa["tocada"] == False:
            soma += faixa["minutos"] 
            return soma
        return "0"
        

#return len(faixas("minutos"))
def registrar(faixas, texto):
    registrada = []
    texto = texto.strip()
    for faixa in faixas:
        if texto == "":
            return None, "Vazio"
       
   
    #8: use os retornos indicados. Ignore espaços nas pontas,
#aceite maiúsculas ou minúsculas e detecte campo vazio (2). Use localizar e trate código
#inexistente (2). Detecte repetições e não altere os dados em nenhuma recusa (2). No sucesso,
#mude apenas tocada da faixa correta para True na lista recebida (2).
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
    return "pendente"


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
#
# 2. Total após o primeiro envio e motivo:
#
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
#
