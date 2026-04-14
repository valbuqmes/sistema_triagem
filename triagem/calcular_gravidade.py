from triagem.classificao_cor import classificar_cor

def calcular_gravidade_sintomas(sintomas, sinais):
    maior = 0

    for valor in sintomas.values():
        maior = max(maior, valor)

    fr = sinais.get("frequencia_respiratoria")
    if fr < 10 or fr > 30:
        maior = max(maior, 4)

   
    fc = sinais.get("frequencia_cardiaca")
    if fc < 50 or fc > 120:
        maior = max(maior, 4)

   
    temp = sinais.get("temperatura", 36)
    if temp >= 39:
        maior = max(maior, 4)
    elif temp <= 35:
        maior = max(maior, 5)

    consciencia = sinais.get("nivel_consciencia", 1)
    maior = max(maior, consciencia)

    dor = sinais.get("dor")
    if dor >= 8:
        maior = max(maior, 4)
    elif dor >= 5:
        maior = max(maior, 3)

    pa = sinais.get("pressao_arterial", "120x80")

    #try:
     #   sistolica = int(pa.split("x")[0])
      #  if sistolica < 90:
       #     maior = max(maior, 5)
        #elif sistolica > 180:
         #   maior = max(maior, 4)
    #except:
     #   pass  # evita erro se usuário digitar errado

    return classificar_cor(maior)