"""Genera el tablero «Concentración de compradores» (capítulo 5 de la serie Kilos y pesos).
Uso: python build_pbip.py <carpeta_salida_pbip> <tema.json> ; después: python aplicar_marca.py ...
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pbip_lib import *
p = Proyecto(sys.argv[1], 'TableroConcentracion', 'C:\\TableroConcentracion\\datos\\')
p.csv_table('Destinos', 'destinos_anual.csv', [('Anio', INT), ('Destino', TXT), ('Toneladas', NUM), ('MilesUSD', NUM)], fmts={'Anio': '0', 'Toneladas': '#,0', 'MilesUSD': '#,0'})
p.csv_table('Clientes', 'clientes_comercio.csv', [('Ranking', INT), ('CodCliente', TXT), ('VentasBrutas', NUM), ('PctClientes', NUM), ('PctVentasAcum', NUM)],
            fmts={'VentasBrutas': '£#,0', 'PctClientes': '0.0', 'PctVentasAcum': '0.0'})
P1 = '0.0%'
p.m('Año elegido', 'Carne', '0', 'IF ( HASONEVALUE ( Destinos[Anio] ), VALUES ( Destinos[Anio] ), CALCULATE ( MAX ( Destinos[Anio] ), REMOVEFILTERS ( Destinos ) ) )', 'Año del segmentador; sin elegir, el último (2025).')
p.m('Valor (M USD)', 'Carne', '#,0.0', 'DIVIDE ( SUM ( Destinos[MilesUSD] ), 1000 )', 'Carne bovina exportada, millones de USD FOB.')
p.m('Participación %', 'Carne', P1, 'DIVIDE ( [Valor (M USD)], CALCULATE ( [Valor (M USD)], REMOVEFILTERS ( Destinos[Destino] ) ) )', 'Parte del valor del año que paga el destino.')
p.m('Índice de concentración', 'Carne', '#,0', 'SUMX ( VALUES ( Destinos[Destino] ), ( [Participación %] * 100 ) ^ 2 )', 'Herfindahl-Hirschman: suma de los cuadrados de las participaciones. 10.000 = un solo comprador.')
p.m('Color año clave', 'Formato', '', 'IF ( SELECTEDVALUE ( Destinos[Anio] ) IN { 2019, 2025 }, "#BF8A30", "#1E8463" )', 'Dorado para 2019 y 2025, los dos años que se comparan; verde para el resto.')
p.m('Mayor comprador %', 'Carne', P1, 'MAXX ( VALUES ( Destinos[Destino] ), [Participación %] )')
p.m('Dos mayores %', 'Carne', P1, 'SUMX ( TOPN ( 2, VALUES ( Destinos[Destino] ), [Valor (M USD)] ), [Participación %] )')
p.m('China %', 'Carne', P1, 'CALCULATE ( [Participación %], Destinos[Destino] = "China" )')
p.m('Estados Unidos %', 'Carne', P1, 'CALCULATE ( [Participación %], Destinos[Destino] = "Estados Unidos" )')
sel = 'VAR A = [Año elegido]\nRETURN\n    CALCULATE ( {e}, REMOVEFILTERS ( Destinos ), Destinos[Anio] = A )'
p.m('Mayor comprador (nombre)', 'Año elegido', '', 'VAR A = [Año elegido]\nVAR T = CALCULATETABLE ( VALUES ( Destinos[Destino] ), REMOVEFILTERS ( Destinos ), Destinos[Anio] = A )\nRETURN\n    MAXX ( TOPN ( 1, T, CALCULATE ( [Valor (M USD)], REMOVEFILTERS ( Destinos ), Destinos[Anio] = A ) ), Destinos[Destino] )')
p.m('Se pierde si se va el mayor %', 'Año elegido', P1, sel.format(e='[Mayor comprador %]'), 'Parte del valor del año que se perdería si el mayor comprador dejara de comprar.')
p.m('Dos mayores, año %', 'Año elegido', P1, sel.format(e='[Dos mayores %]'))
p.m('Índice, año', 'Año elegido', '#,0', sel.format(e='[Índice de concentración]'))
p.m('Participación, año %', 'Año elegido', P1, 'VAR A = [Año elegido]\nRETURN\n    CALCULATE ( [Participación %], Destinos[Anio] = A )')
p.m('Valor, año (M USD)', 'Año elegido', '#,0.0', 'VAR A = [Año elegido]\nRETURN\n    CALCULATE ( [Valor (M USD)], Destinos[Anio] = A )')
p.m('Ventas clientes', 'Comercio', '£#,0', 'SUM ( Clientes[VentasBrutas] )')
p.m('% ventas del 20% que más compra', 'Comercio', P1, 'DIVIDE ( CALCULATE ( [Ventas clientes], Clientes[PctClientes] <= 20 ), CALCULATE ( [Ventas clientes], REMOVEFILTERS ( Clientes ) ) )')
p.m('% ventas del mayor cliente', 'Comercio', P1, 'DIVIDE ( CALCULATE ( [Ventas clientes], Clientes[Ranking] = 1 ), CALCULATE ( [Ventas clientes], REMOVEFILTERS ( Clientes ) ) )')
p.m('% ventas de los 10 mayores', 'Comercio', P1, 'DIVIDE ( CALCULATE ( [Ventas clientes], Clientes[Ranking] <= 10 ), CALCULATE ( [Ventas clientes], REMOVEFILTERS ( Clientes ) ) )')
p.m('Índice de concentración clientes', 'Comercio', '#,0.0', 'VAR T = CALCULATE ( [Ventas clientes], REMOVEFILTERS ( Clientes ) )\nRETURN\n    SUMX ( Clientes, ( DIVIDE ( Clientes[VentasBrutas], T ) * 100 ) ^ 2 )')
p.m('% ventas acumulado', 'Comercio', '0.0', 'MAX ( Clientes[PctVentasAcum] )', 'Curva de Pareto: ventas acumuladas desde el cliente que más compra.')
p.m('Fuentes (texto)', 'Textos', '', '"INAC (carne bovina por destino) y UCI Online Retail II"')
p.modelo()
FM, FC = p.FM, p.FC
p.page('p1', '1 · Dos compradores'); p.page('p2', '2 · El índice'); p.page('p3', '3 · Si se va el mayor'); p.page('p4', '4 · Concentrar no es depender')
p.titulo('p1', 'Hace 6 años, uno solo pagaba el 59%'); p.subtitulo('p1', 'Fuentes (texto)')
p.vis('p1', 'linea', 'lineChart', 24, 88, 920, 616, roles={"Category": [FC('Destinos', 'Anio')], "Y": [FM('Dos mayores %'), FM('China %'), FM('Estados Unidos %')]},
      title='Parte del valor de la carne bovina exportada (2004-2025)', sort=(FC('Destinos', 'Anio'), 'Ascending'), z=1)
p.insight('p1', 960, 88, 296, 616, 'Lo que muestran los datos', ['En 2019 China pagó el 59% del valor de la carne bovina exportada.',
          'En 2025 Estados Unidos pagó el 34,4% y China el 26,3%. Juntos siguen siendo 61%, pero ya no depende todo de uno.'])
p.titulo('p2', 'La dependencia bajó casi a la mitad desde 2019'); p.subtitulo('p2', 'Fuentes (texto)')
p.vis('p2', 'hhi', 'clusteredColumnChart', 24, 88, 920, 616, roles={"Category": [FC('Destinos', 'Anio')], "Y": [FM('Índice de concentración')]},
      title='Índice de concentración de compradores (10.000 = un solo comprador)', sort=(FC('Destinos', 'Anio'), 'Ascending'), z=1,
      objects={"dataPoint": [{"properties": {"fill": {"solid": {"color": {"expr": FM('Color año clave')}}}}}]})
p.insight('p2', 960, 88, 296, 616, 'Cómo se calcula', ['El índice suma el cuadrado de la participación de cada país. Si un solo país comprara todo, daría 10.000. Si compraran muchos en partes iguales, se acercaría a 0.',
          'Pasó de 3.760 en 2019 a 2.046 en 2025.'])
p.titulo('p3', '¿Qué pasa si se va el mayor comprador?'); p.subtitulo('p3', 'Fuentes (texto)')
s3 = p.slicer('p3', FC('Destinos', 'Anio'), 'Año')
for i, (k, m_, t) in enumerate([('k1', 'Mayor comprador (nombre)', 'Mayor comprador del año'), ('k2', 'Se pierde si se va el mayor %', 'Parte del valor que se pierde'), ('k3', 'Dos mayores, año %', 'Los dos mayores, juntos'), ('k4', 'Índice, año', 'Índice de concentración')]):
    p.card('p3', k, 24 + i * 310, 88, 294, 120, m_, t, z=i + 1)
p.vis('p3', 'tabla', 'tableEx', 24, 224, 920, 480, roles={"Values": [FC('Destinos', 'Destino'), FM('Valor, año (M USD)'), FM('Participación, año %')]},
      title='Destinos del año elegido', sort=(FM('Valor, año (M USD)'), 'Descending'), z=10)
p.insight('p3', 960, 224, 296, 480, 'Lo que muestran los datos', ['En 2019, si China dejaba de comprar se perdía el 59% del valor. En 2025, si se va Estados Unidos, el 34%.',
          'El tamaño de un comprador importa menos que lo que pasa si se va.'])
p.titulo('p4', 'Concentrar no es lo mismo que depender'); p.subtitulo('p4', 'Fuentes (texto)')
for i, (k, m_, t) in enumerate([('k1', '% ventas del 20% que más compra', 'Ventas del 20% de clientes que más compra'), ('k2', '% ventas del mayor cliente', 'Ventas del mayor cliente'), ('k3', '% ventas de los 10 mayores', 'Ventas de los 10 mayores clientes'), ('k4', 'Índice de concentración clientes', 'Índice de concentración')]):
    p.card('p4', k, 24 + i * 310, 88, 294, 120, m_, t, z=i + 1)
p.vis('p4', 'pareto', 'lineChart', 24, 224, 920, 480, roles={"Category": [FC('Clientes', 'PctClientes')], "Y": [FM('% ventas acumulado')]},
      title='Curva de Pareto: % de clientes (del que más compra al que menos) y % acumulado de las ventas', sort=(FC('Clientes', 'PctClientes'), 'Ascending'), z=10)
p.insight('p4', 960, 224, 296, 480, 'Lo que muestran los datos', ['En el comercio online, el 20% de los clientes hace el 77% de las ventas. Pero el mayor cliente pesa 3,4% y los 10 mayores, 16%.',
          'Las ventas se concentran en un grupo, no en uno solo. En la carne, en cambio, el mayor comprador pesa un tercio.'])
p.no_filtrar['p3'] = (s3, [])
p.informe(sys.argv[2])
doc_medidas(p, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'modelo-y-medidas.md'), 'Modelo y medidas · Concentración de compradores',
            'Dos tablas independientes, una por caso. No hace falta calendario: el año viene en la columna `Anio`.',
            [('Destinos', 'Carne bovina exportada por destino y año, 2004-2025 (INAC)'), ('Clientes', 'Clientes identificados del comercio online, ordenados por ventas, con su lugar en la curva de Pareto')])
