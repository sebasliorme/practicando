def sistema_frances(capital, tcea, meses):
    tcea = tcea / 100
    tem = (1 + tcea) ** (1/12) - 1

    cuota = capital * (tem * (1 + tem) ** meses) / ((1 + tem) ** meses - 1)
    total_intereses = cuota * meses - capital

    print("-"*64)
    print("MES |   CUOTA   |  INTERES | AMORTIZACIÓN |    SALDO")
    print("-"*64)

    saldo = capital

    for mes in range(1, meses + 1):
        interes = saldo * tem
        amort = cuota - interes
        saldo -= amort
        if mes == meses:
            saldo = 0

        print(f"{mes:>3} | {cuota:>9.2f} | {interes:>8.2f} | {amort:>11.2f} | {saldo:>9.2f}")

    return capital, cuota, total_intereses


capital, cuota, intereses = sistema_frances(120000, 10, 12)
print("-"*64)
print(f"CAPITAL:     ${capital:,.2f}")
print(f"CUOTA FIJA:  ${cuota:,.2f}")
print(f"INTERESES:   ${intereses:,.2f}")

