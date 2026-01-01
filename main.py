import openpyxl
from openpyxl.styles import Border, Side


def ler_numeros_do_arquivo():
    with open("numeros.txt", "r") as arquivo:
        numeros = [int(linha.strip()) for linha in arquivo]

    return sorted(numeros)


def definir_frequencia(numeros):
    frequencia = {}
    for numero in numeros:
        if numero in frequencia:
            frequencia[numero] += 1
        else:
            frequencia[numero] = 1
    return frequencia


def definir_frequencia_acumulada(frequencia):
    frequencia_acumulada = {}
    acumulado = 0
    for numero in frequencia.keys():
        acumulado += frequencia[numero]
        frequencia_acumulada[numero] = acumulado
    return frequencia_acumulada


def frequencia_relativa(frequencia, total_numeros):
    frequencia_rel = {}
    total_numeros = sum(frequencia.values())
    for numero, freq in frequencia.items():
        frequencia_rel[numero] = freq / total_numeros
    return frequencia_rel


def frequencia_acumulada_relativa(frequencia_rel):
    frequencia_acum_rel = {}
    acumulado = 0
    for numero in frequencia_rel.keys():
        acumulado += frequencia_rel[numero]
        frequencia_acum_rel[numero] = acumulado
    return frequencia_acum_rel

def gerar_excel(frequencia, frequencia_acumulada, frequencia_rel, frequencia_acumulada_relativa):
    wb = openpyxl.Workbook()
    ws = wb.active

    ws.append(["Tabela de Frequências Simples"])
    ws.merge_cells('A1:E1')
    ws.append(["Número", "Frequência", "Frequência Acumulada", "Frequência Relativa", "Frequência Acumulada Relativa"])
    

    for i, numero in enumerate(frequencia.keys(), start=1):
        ws.cell(row=i+2, column=1, value=numero)
        ws.cell(row=i+2, column=2, value=frequencia[numero])
        ws.cell(row=i+2, column=3, value=frequencia_acumulada[numero])
        ws.cell(row=i+2, column=4, value=frequencia_rel[numero])
        ws.cell(row=i+2, column=5, value=frequencia_acumulada_relativa[numero])

    ws['A13'] = "Total"
    ws['B13'] = sum(frequencia.values())
    ws['D13'] = sum(frequencia_rel.values())
    ws.column_dimensions['A'].width = 11
    ws.column_dimensions['B'].width = 16
    ws.column_dimensions['C'].width = 21
    ws.column_dimensions['D'].width = 20
    ws.column_dimensions['E'].width = 28
    ws['A1'].fill = openpyxl.styles.PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
    ws['A1'].alignment = openpyxl.styles.Alignment(horizontal='center')
    

    borda = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    borda_topo_grossa = Border(
        top=Side(style='thick'),
        left=Side(style='thin'),
        right=Side(style='thin'),
        bottom=Side(style='thin')
    )

    for row in ws.iter_rows(min_row=2, max_row=12, min_col=1, max_col=5):
        for cell in row:
            cell.border = borda

    for cell in ws.iter_rows(min_row=13, max_row=13, min_col=1, max_col=5):
        for c in cell:
            c.border = borda_topo_grossa

    ws.alignment = openpyxl.styles.Alignment(horizontal='center')

    wb.save("frequencias.xlsx")



if __name__ == "__main__":
    numeros = ler_numeros_do_arquivo()
    frequencia = definir_frequencia(numeros)
    frequencia_acumulada = definir_frequencia_acumulada(frequencia)
    frequencia_rel = frequencia_relativa(frequencia, len(numeros))
    frequencia_acumulada_relativa = frequencia_acumulada_relativa(frequencia_rel)
    gerar_excel(frequencia, frequencia_acumulada, frequencia_rel, frequencia_acumulada_relativa)