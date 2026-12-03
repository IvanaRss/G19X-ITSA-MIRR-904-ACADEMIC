import unicodedata


def normalizar_texto(texto):
    texto = str(texto or "").lower()
    texto = unicodedata.normalize("NFKD", texto)
    return "".join(
        caracter
        for caracter in texto
        if not unicodedata.combining(caracter)
    )


def calcular_riesgo_prioridad(tipo_documento, descripcion, urgencia):
    tipo = normalizar_texto(tipo_documento)
    texto = normalizar_texto(f"{tipo_documento} {descripcion}")
    urgencia = normalizar_texto(urgencia)

    palabras_alto_riesgo = [
        "demanda",
        "litigio",
        "incumplimiento",
        "sancion",
        "penal",
        "indemnizacion",
        "rescisión",
        "rescision",
        "terminacion",
        "confidencial",
        "datos personales",
        "propiedad intelectual",
    ]

    palabras_riesgo_medio = [
        "contrato",
        "convenio",
        "obligacion",
        "pago",
        "plazo",
        "renovacion",
        "responsabilidad",
        "juridico",
    ]

    if any(palabra in texto for palabra in palabras_alto_riesgo):
        riesgo = "alto"
    elif (
        any(palabra in texto for palabra in palabras_riesgo_medio)
        or tipo in ["contrato", "convenio", "documento juridico"]
    ):
        riesgo = "medio"
    else:
        riesgo = "bajo"

    if riesgo == "alto" or urgencia == "alta":
        prioridad = "alta"
    elif riesgo == "medio" or urgencia == "media":
        prioridad = "media"
    else:
        prioridad = "baja"

    return riesgo, prioridad
