FERIADOS = {
    "BR": {
        (1, 1): "Ano Novo",
        (4, 21): "Tiradentes",
        (5, 1): "Dia do Trabalhador",
        (9, 7): "Independência",
        (10, 12): "Nossa Senhora Aparecida",
        (11, 2): "Finados",
        (11, 15): "Proclamação da República",
        (12, 25): "Natal",
    },
    "AR": {
        (1, 1): "Año Nuevo",
        (5, 1): "Día del Trabajador",
        (5, 25): "Revolución de Mayo",
        (7, 9): "Independencia",
        (12, 25): "Navidad",
    }
}

def get_feriado(pais, mes, dia):
    return FERIADOS.get(pais, {}).get((mes, dia))