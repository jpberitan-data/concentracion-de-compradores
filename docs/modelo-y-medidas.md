# Modelo y medidas · Concentración de compradores

Dos tablas independientes, una por caso. No hace falta calendario: el año viene en la columna `Anio`.

## Tablas

| Tabla | Contenido |
|---|---|
| `Destinos` | Carne bovina exportada por destino y año, 2004-2025 (INAC) |
| `Clientes` | Clientes identificados del comercio online, ordenados por ventas, con su lugar en la curva de Pareto |

## Medidas (21)

Van en la tabla `Medidas`. Los nombres tienen que ser exactamente estos, porque unas medidas usan otras.

### Carne

**Año elegido** · formato `0`

Año del segmentador; sin elegir, el último (2025).

```dax
Año elegido =
IF ( HASONEVALUE ( Destinos[Anio] ), VALUES ( Destinos[Anio] ), CALCULATE ( MAX ( Destinos[Anio] ), REMOVEFILTERS ( Destinos ) ) )
```

**Valor (M USD)** · formato `#,0.0`

Carne bovina exportada, millones de USD FOB.

```dax
Valor (M USD) =
DIVIDE ( SUM ( Destinos[MilesUSD] ), 1000 )
```

**Participación %** · formato `0.0%`

Parte del valor del año que paga el destino.

```dax
Participación % =
DIVIDE ( [Valor (M USD)], CALCULATE ( [Valor (M USD)], REMOVEFILTERS ( Destinos[Destino] ) ) )
```

**Índice de concentración** · formato `#,0`

Herfindahl-Hirschman: suma de los cuadrados de las participaciones. 10.000 = un solo comprador.

```dax
Índice de concentración =
SUMX ( VALUES ( Destinos[Destino] ), ( [Participación %] * 100 ) ^ 2 )
```

**Color año clave**

Dorado para 2019 y 2025, los dos años que se comparan; verde para el resto.

```dax
Color año clave =
IF ( SELECTEDVALUE ( Destinos[Anio] ) IN { 2019, 2025 }, "#BF8A30", "#1E8463" )
```

**Mayor comprador %** · formato `0.0%`

```dax
Mayor comprador % =
MAXX ( VALUES ( Destinos[Destino] ), [Participación %] )
```

**Dos mayores %** · formato `0.0%`

```dax
Dos mayores % =
SUMX ( TOPN ( 2, VALUES ( Destinos[Destino] ), [Valor (M USD)] ), [Participación %] )
```

**China %** · formato `0.0%`

```dax
China % =
CALCULATE ( [Participación %], Destinos[Destino] = "China" )
```

**Estados Unidos %** · formato `0.0%`

```dax
Estados Unidos % =
CALCULATE ( [Participación %], Destinos[Destino] = "Estados Unidos" )
```

### Año elegido

**Mayor comprador (nombre)**

```dax
Mayor comprador (nombre) =
VAR A = [Año elegido]
VAR T = CALCULATETABLE ( VALUES ( Destinos[Destino] ), REMOVEFILTERS ( Destinos ), Destinos[Anio] = A )
RETURN
    MAXX ( TOPN ( 1, T, CALCULATE ( [Valor (M USD)], REMOVEFILTERS ( Destinos ), Destinos[Anio] = A ) ), Destinos[Destino] )
```

**Se pierde si se va el mayor %** · formato `0.0%`

Parte del valor del año que se perdería si el mayor comprador dejara de comprar.

```dax
Se pierde si se va el mayor % =
VAR A = [Año elegido]
RETURN
    CALCULATE ( [Mayor comprador %], REMOVEFILTERS ( Destinos ), Destinos[Anio] = A )
```

**Dos mayores, año %** · formato `0.0%`

```dax
Dos mayores, año % =
VAR A = [Año elegido]
RETURN
    CALCULATE ( [Dos mayores %], REMOVEFILTERS ( Destinos ), Destinos[Anio] = A )
```

**Índice, año** · formato `#,0`

```dax
Índice, año =
VAR A = [Año elegido]
RETURN
    CALCULATE ( [Índice de concentración], REMOVEFILTERS ( Destinos ), Destinos[Anio] = A )
```

**Participación, año %** · formato `0.0%`

```dax
Participación, año % =
VAR A = [Año elegido]
RETURN
    CALCULATE ( [Participación %], Destinos[Anio] = A )
```

**Valor, año (M USD)** · formato `#,0.0`

```dax
Valor, año (M USD) =
VAR A = [Año elegido]
RETURN
    CALCULATE ( [Valor (M USD)], Destinos[Anio] = A )
```

### Comercio

**Ventas clientes** · formato `£#,0`

```dax
Ventas clientes =
SUM ( Clientes[VentasBrutas] )
```

**% ventas del 20% que más compra** · formato `0.0%`

```dax
% ventas del 20% que más compra =
DIVIDE ( CALCULATE ( [Ventas clientes], Clientes[PctClientes] <= 20 ), CALCULATE ( [Ventas clientes], REMOVEFILTERS ( Clientes ) ) )
```

**% ventas del mayor cliente** · formato `0.0%`

```dax
% ventas del mayor cliente =
DIVIDE ( CALCULATE ( [Ventas clientes], Clientes[Ranking] = 1 ), CALCULATE ( [Ventas clientes], REMOVEFILTERS ( Clientes ) ) )
```

**% ventas de los 10 mayores** · formato `0.0%`

```dax
% ventas de los 10 mayores =
DIVIDE ( CALCULATE ( [Ventas clientes], Clientes[Ranking] <= 10 ), CALCULATE ( [Ventas clientes], REMOVEFILTERS ( Clientes ) ) )
```

**Índice de concentración clientes** · formato `#,0.0`

```dax
Índice de concentración clientes =
VAR T = CALCULATE ( [Ventas clientes], REMOVEFILTERS ( Clientes ) )
RETURN
    SUMX ( Clientes, ( DIVIDE ( Clientes[VentasBrutas], T ) * 100 ) ^ 2 )
```

**% ventas acumulado** · formato `0.0`

Curva de Pareto: ventas acumuladas desde el cliente que más compra.

```dax
% ventas acumulado =
MAX ( Clientes[PctVentasAcum] )
```

### Textos

**Fuentes (texto)**

```dax
Fuentes (texto) =
"INAC (carne bovina por destino) y UCI Online Retail II"
```
