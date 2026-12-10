# El robot: piezas, electrónica y cableado

[Volver al inicio](index.md)

## Qué versión es

- **Cuerpo**: OpenQuad v2 (tapas, placas, plataformas y asa).
- **Patas**: v4. El muslo son dos mitades que abrazan la tibia, y los pies son de silicona moldeada sobre la punta de la tibia.
- **Delante y detrás**: la parte delantera es el extremo negro, con los pies amarillos. La tapa amarilla es la parte trasera, con los pies grises.

![Siluetas de las piezas de pata v2 y v4](img/piezas-patas-v2-v4.jpg)

*Las piezas de pata v2 (izquierda) y v4 (derecha), dibujadas a partir de los STL del repo. Las del robot son las v4.*

## Piezas impresas

**Cuerpo (v2)**

| Pieza | Fichero | Cantidad |
|---|---|---|
| Tapa delantera | `front_cover_v2` | 1 |
| Tapa trasera | `back_cover_v2` | 1 |
| Tapa superior | `top_cover_v2` | 1 |
| Tapa inferior | `bottom_cover_v2` o sus dos mitades | 1 o 2 |
| Asa | `handle_v2` | 1 |
| Placas delanteras, interior y exterior | `front_in_plate_v2`, `front_out_plate_v2` | 2 |
| Placas traseras, interior y exterior | `back_in_plate_v2`, `back_out_plate_v2` | 2 |
| Plataformas laterales | `plateform_left_side_v2_rescaled`, `plateform_right_side_v2_rescaled` | 2 |
| Soporte de la Raspberry Pi | `RPI4+Mano_board_plateform_v2` | 1 |

Los ficheros `_rescaled` existen porque los originales de las plataformas estaban a una escala diez veces mayor.

**Patas (v4), cuatro en total**

| Pieza | Fichero | Cantidad |
|---|---|---|
| Cadera | `hip_v2` | 4 |
| Muslo, dos mitades | `R_shoulder_1-2`, `R_shoulder_2-2` | 4 + 4 |
| Tapa del muslo | `R_shoulder_cover` | 4 |
| Tibia, dos mitades | `R_leg_1-2`, `R_leg_2-2` | 4 + 4 |
| Poleas | `shoulder_pulley_for_V4`, `leg_pulley_for_V4` | 4 + 4 |
| Molde de los pies (herramienta) | `foot_mold_for_V4_legs` | 3 piezas |

Las piezas de las patas izquierdas se imprimen en espejo. Esta lista está reconstruida a partir de las notas de 2020 y de lo que se ve en el robot; no hay un registro de impresión.

## Medidas de las patas

Comprobadas el 10 de diciembre de 2026 sobre los STL de las piezas v4. Son las que usa `mini_ros/config/spot_params.yaml`.

| Parámetro | Valor | Qué es | De dónde sale |
|---|---|---|---|
| `shoulder_length` | 0.0585 m | Distancia lateral del eje de giro de la cadera al plano de la tibia | Medido en las mallas |
| `elbow_length` | 0.119 m | Muslo, de eje a eje | Medido en el STL (119,5 mm) |
| `wrist_length` | 0.127 m | Tibia, del eje de la rodilla al centro del pie | 123 mm hasta el tornillo del pie; el resto depende del pie de silicona |
| `hip_x` | 0.27 m | Distancia entre ejes delanteros y traseros | Modelo del cuerpo v2 |
| `hip_y` | 0.078 m | Separación lateral entre ejes de cadera | Modelo del cuerpo v2 |

La tibia es la única medida con margen (unos 5 mm): conviene medirla en el robot, del eje de la rodilla al centro de la bola de silicona.

## Electrónica

- Raspberry Pi 3 B+ con Ubuntu 18.04 y ROS Melodic.
- Placa controladora "Spot Micro Controller" revisión R4, con una Teensy encima.
- 12 servos DS3218MG de 270°.
- Batería LiPo de 2 celdas (7,4 V) y 6000 mAh.
- Regulador YEP 20A SBEC para los servos.
- Placa de distribución Matek V3.1, con salida de 5 V para la Pi y la controladora.
- Adaptador Bluetooth USB Belkin, para el mando de PS3.

![Vista superior de la electrónica](img/electronica-vista-superior.jpg)

*De arriba abajo: la Matek, la Raspberry Pi y la placa controladora con la Teensy. El regulador de los servos está en primer plano.*

## Alimentación

La batería alimenta dos ramas separadas:

| Rama | Regulador | Alimenta |
|---|---|---|
| Servos | YEP 20A SBEC | Los 12 servos, por la entrada `SERVO POWER IN` de la controladora |
| Electrónica | Matek V3.1, salida de 5 V | La controladora (entrada `5V IN`) y la Pi (por micro-USB) |

![Regulador de los servos](img/sbec-yep-20a.jpg)

El SBEC tiene la tensión de salida seleccionable con un puente: 5.0, 5.5, 6.0, 7.0 o 9.0 V. Los servos admiten 6,8 V como máximo, así que el puente tiene que estar en 6.0 o menos. **Pendiente de confirmar** midiendo la salida con un polímetro.

![Placa de distribución Matek](img/matek-pdb.jpg)

## Conexión entre la Pi y la controladora

| Raspberry Pi | Controladora | Cable |
|---|---|---|
| Pin 8 (TX) | `SERIAL RX` | Azul o verde |
| Pin 10 (RX) | `SERIAL TX` | Azul o verde |
| Pin 4 (5 V) | `SWITCH on/off` | Rojo |

- La comunicación es por puerto serie (`/dev/ttyS0` a 500000 baudios). El USB de la Teensy solo se usa para grabarle el firmware.
- No hay cable de masa entre las dos placas: la comparten a través de la Matek.
- El conector `SWITCH on/off` está pensado para un pulsador de encendido. Como el robot no lo tiene, el cable rojo a 5 V hace de pulsador siempre apretado y la controladora se enciende al conectar la batería.

![Conectores SWITCH y SERIAL de la controladora](img/conectores-switch-serial.jpg)

![Cableado de la placa controladora](img/placa-controladora-cableado.jpg)

## Batería

| Tensión por celda | Total | Qué hacer |
|---|---|---|
| 4,20 V | 8,4 V | Llena |
| 3,8 V | 7,6 V | Nivel para guardarla |
| 3,5 V | 7,0 V | Parar y recargar |
| Menos de 3,0 V | Menos de 6,0 V | Dañada, no recargar |

- Se carga con un Turnigy E3 por el conector blanco de balanceo, en la ranura de 2 celdas. Tarda entre 3 y 4 horas desde media carga.
- El 10 de diciembre de 2026 marcaba 3,74 V y 3,79 V por celda después de seis años guardada.
