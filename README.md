# Concentración de compradores · tablero en Power BI

¿Cuánto depende un negocio de sus compradores más grandes? Tablero de 4 páginas que lo mide en dos casos: la carne bovina que exporta Uruguay (2004-2025) y un comercio online del Reino Unido (2009-2011).

## Lo que muestran los datos

En 2025, Estados Unidos y China pagaron juntos el 61% del valor de la carne bovina exportada: 6 de cada 10 dólares. Parece mucho, pero en 2019 China sola pagaba el 59%.

El índice de concentración (la suma de los cuadrados de las participaciones; 10.000 sería un solo comprador) pasó de 3.760 en 2019 a 2.046 en 2025: la dependencia bajó casi a la mitad.

En el comercio online, el 20% de los clientes hace el 77% de las ventas, pero el mayor cliente pesa 3,4% y los 10 mayores el 16%. Concentrar ventas en un grupo no es lo mismo que depender de uno solo.

![Lámina del capítulo 5](capturas/vista-previa.png)

> Lámina del post de LinkedIn, dibujada con los mismos datos del tablero. Las capturas de Power BI se suman al guardar el .pbix.

## Páginas

1. **Hace 6 años, uno solo pagaba el 59%:** participación de China, Estados Unidos y los dos mayores compradores, año por año.
2. **La dependencia bajó casi a la mitad desde 2019:** índice de concentración por año.
3. **¿Qué pasa si se va el mayor comprador?:** para el año elegido, cuánto valor se perdería y el detalle por destino.
4. **Concentrar no es lo mismo que depender:** curva de Pareto de los clientes del comercio online.

## Fuentes

- Instituto Nacional de Carnes (INAC), exportaciones de carne bovina por destino, mensual desde 2004: https://www.inac.uy/innovaportal/v/5540/37/innova.bs/exportaciones
- UCI Machine Learning Repository, Online Retail II (Daqing Chen, 2019), CC BY 4.0: https://archive.ics.uci.edu/dataset/502/online+retail+ii

Los CSV se arman con `scripts/preparar_datos.py` a partir de los repos [exportaciones-carne-uruguay](https://github.com/jpberitan-data/exportaciones-carne-uruguay) y [ventas-retail-online](https://github.com/jpberitan-data/ventas-retail-online).

## Medida destacada

```dax
Índice de concentración =
SUMX ( VALUES ( Destinos[Destino] ), ( [Participación %] * 100 ) ^ 2 )
```

## Cómo está armado

| Carpeta | Qué tiene |
|---|---|
| `datos/` | Los CSV que carga el tablero |
| `pbip/` | El proyecto de Power BI (modelo TMDL e informe PBIR) |
| `scripts/` | Los scripts de Python que preparan los datos y generan el proyecto |
| `docs/modelo-y-medidas.md` | Tablas, relaciones y el DAX de cada medida |
| `tema/` | Tema de Power BI y monograma |

Para abrirlo, seguí [`GUIA-paso-a-paso.md`](GUIA-paso-a-paso.md). El proyecto se generó con `scripts/build_pbip.py` y después `scripts/aplicar_marca.py`, que aplica la identidad visual: franja verde con el monograma, acentos dorados y tipografía Roboto.

## Parte de la serie «Kilos y pesos»

Seis tableros con datos públicos que desarman totales que parecen simples: ¿se vendió más, o se vendió más caro?

| Capítulo | Tablero | Pregunta |
|---|---|---|
| 1 | [Exportaciones de carne](https://github.com/jpberitan-data/exportaciones-carne-uruguay) | ¿El récord de 2025 fue de toneladas o de precio? |
| 2 | [Inflación de alimentos](https://github.com/jpberitan-data/inflacion-alimentos-uruguay) | ¿Qué empuja la inflación, y por qué la carne? |
| 3 | [Del puerto al súper](https://github.com/jpberitan-data/del-puerto-al-super) | Si afuera pagan más por la carne, ¿acá la pagamos más cara? |
| 4 | [Ventas de un comercio online](https://github.com/jpberitan-data/ventas-retail-online) | ¿Creció por más pedidos o por más ticket? |
| 5 | [Concentración de compradores](https://github.com/jpberitan-data/concentracion-de-compradores) | ¿Cuánto se depende de los clientes más grandes? |
| 6 | [Plantilla de precio, volumen y mezcla](https://github.com/jpberitan-data/plantilla-precio-volumen-mezcla) | ¿Cómo desarmar cualquier total en tres efectos? |

## Contacto

[LinkedIn](https://www.linkedin.com/in/jpberitan-data/)
