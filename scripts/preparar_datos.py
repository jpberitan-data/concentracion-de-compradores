"""Arma los dos CSV del tablero a partir de los repos de la serie.
Uso: python preparar_datos.py <repo exportaciones-carne-uruguay> <repo ventas-retail-online> <carpeta datos>
"""
import sys, pandas as pd
carne, retail, out = sys.argv[1:4]
d = pd.read_csv(f'{carne}/datos/exp_bovina_destino.csv', parse_dates=['Fecha'])
dd = pd.read_csv(f'{carne}/datos/dim_destino.csv')
d = d.merge(dd[['CodDestino', 'Destino']]); d['Anio'] = d.Fecha.dt.year
a = d.groupby(['Anio', 'Destino'], as_index=False)[['Toneladas', 'MilesUSD']].sum()
a.round(3).to_csv(f'{out}/destinos_anual.csv', index=False)
c = pd.read_csv(f'{retail}/datos/dim_cliente.csv')
c = c[c.Identificado == True].sort_values('VentasBrutas', ascending=False).reset_index(drop=True)
c['Ranking'] = c.index + 1
c['PctClientes'] = (c.Ranking / len(c) * 100).round(3)
c['PctVentasAcum'] = (c.VentasBrutas.cumsum() / c.VentasBrutas.sum() * 100).round(3)
c[['Ranking', 'CodCliente', 'VentasBrutas', 'PctClientes', 'PctVentasAcum']].to_csv(f'{out}/clientes_comercio.csv', index=False)
print(len(a), 'filas destino-año;', len(c), 'clientes')
