# Cómo arrancarlo y moverlo

[Volver al inicio](index.md)

## Antes de encender

- Para las primeras pruebas, el robot sobre un soporte con las cuatro patas en el aire.
- La batería y su cable, apartados de las patas.
- El cable rojo de `SWITCH on/off` en el pin 4 de la Pi (ver [cableado](hardware.md)).
- Si la Pi arranca con el cable de red puesto y luego se quita, deja de responder por wifi. Arrancarla ya sin cable.

Al conectar la batería arrancan la Pi y la controladora, y el robot se pone de pie él solo.

## Con el mando de PS3

En una terminal de la Pi:

```
source /opt/ros/melodic/setup.bash
source ~/yellow_robot/OpenQuad_V2/yellow_ros/devel/setup.bash
sudo sixad --start
```

Pulsar el botón PS del mando y esperar a que conecte. En una segunda terminal, con los mismos dos `source`:

```
roslaunch mini_ros spot_real.launch
```

- El mando está emparejado con el adaptador Bluetooth Belkin. Con ese adaptador no hace falta el comando `hciattach` de las notas de 2020.
- Si se cambia de adaptador, hay que volver a emparejar: mando conectado por USB a la Pi y `sudo ~/sixpair/sixpair`.
- El mando no sirve conectado por cable: los botones y ejes cambian de número respecto a Bluetooth.

## Sin mando

En la Pi hay un launch que arranca solo el enlace con la Teensy y el nodo del robot:

```
roslaunch ~/prueba/sin_mando.launch
```

Con eso el robot se queda de pie. Para andar hacia delante al 30 % durante 10 segundos y parar:

```
timeout -s INT 10 rostopic pub -r 20 /mini_cmd mini_ros/MiniCmd "{motion: Go, movement: Stepping, x_velocity: 0.3}"
timeout -s INT 3 rostopic pub -r 20 /mini_cmd mini_ros/MiniCmd "{motion: Stop, movement: Stepping}"
```

**Hay que enviar siempre la orden de parada.** Si solo se corta la orden de andar, el robot sigue andando. Sin mando no hay botón de emergencia: la parada de verdad es desconectar la batería.

## Apagar

```
sudo shutdown -h now
```

Esperar a que la Pi deje de responder antes de desconectar la batería. El apagado tarda más de un minuto; está pendiente averiguar qué servicio lo retrasa.

## Dónde se ajusta cada cosa

| Qué | Fichero |
|---|---|
| Medidas de las patas, altura, `com_offset`, parámetros del paso | `mini_ros/config/spot_params.yaml` |
| Sensibilidad del mando | `mini_ros/config/joy_params.yaml` |
| Ejes y botones del mando | `mini_ros/launch/spot_real.launch` |
| Calibración de los servos | `spot_real/Control/Teensy/SpotMiniMini/src/main.cpp` (hay que regrabar la Teensy) |

Los ficheros `.yaml` se leen al lanzar, así que basta con editar y volver a lanzar.
