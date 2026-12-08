def formatar_valor_centavos(valor_centavos):
    sinal = "-" if valor_centavos < 0 else ""

    reais, centavos = divmod(abs(valor_centavos), 100)

    reais_formatados = f"{reais:,}".replace(",", ".")

    return f"{sinal}{reais_formatados},{centavos:02d}"


def formatar_valor_csv(valor_centavos):
    sinal = "-" if valor_centavos < 0 else ""

    reais, centavos = divmod(abs(valor_centavos), 100)

    return f"{sinal}{reais},{centavos:02d}"

