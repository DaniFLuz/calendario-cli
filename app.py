import calendar
from feriados import get_feriado

def mostrar_calendario(ano, mes, pais):
    cal = calendar.monthcalendar(ano, mes)

    print(f"\n📅 {calendar.month_name[mes]} {ano} ({pais})\n")
    print("Mo Tu We Th Fr Sa Su")

    for semana in cal:
        linha = ""
        for dia in semana:
            if dia == 0:
                linha += "   "
            else:
                feriado = get_feriado(pais, mes, dia)

                if feriado:
                    linha += f"[{dia:2}*]"
                else:
                    linha += f"[{dia:2}] "

            linha += " "
        print(linha)

    print("\nLegenda: * = feriado\n")


def main():
    ano = int(input("Ano: "))
    mes = int(input("Mês (1-12): "))
    pais = input("País (BR/AR): ").upper()

    mostrar_calendario(ano, mes, pais)


if __name__ == "__main__":
    main()