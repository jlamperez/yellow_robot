# Yellow robot: estado del proyecto

Cuadrúpedo impreso en 3D basado en el [OpenQuad V2 de elpimous](https://github.com/elpimous/yellow_robot), con el software de control de spot_mini_mini. Lo monté en 2020 y lo retomé en diciembre de 2026.

![El robot sobre el soporte de pruebas](img/robot-en-soporte-lado.jpg)

## Estado actual (10 de diciembre de 2026)

| Qué | Estado |
|---|---|
| Raspberry Pi, Teensy, servos y batería | Funcionan después de seis años parados |
| Código de la Pi | Actualizado a la última versión del repo, con las medidas de las patas v4 |
| Ponerse de pie | Funciona |
| Marcha en el aire (robot sobre soporte) | Funciona: trote, avanza hacia delante |
| Marcha en el suelo | **Pendiente de probar** |
| Mando de PS3 | Emparejado, pero sin batería; pendiente de cargar |
| Simulación (URDF) | Tiene tres fallos conocidos, sin corregir |

El problema que dejó el proyecto parado en 2020 era que el robot se iba de morros al empezar a andar. La prueba en el suelo dirá si las medidas corregidas lo arreglan.

## Siguiente paso

1. Cargar la batería del robot y el mando.
2. Prueba en el suelo, sujetando el robot del asa y con pasos cortos.
3. Si se inclina hacia delante, ajustar `com_offset` en `spot_params.yaml`, empezando por `-0.02`.

## Diario

- [10 de diciembre de 2026: vuelta al proyecto y primeros pasos en el aire](diario/2026-12-10.md)

## Referencia rápida

- [El robot: piezas, electrónica y cableado](hardware.md)
- [Cómo arrancarlo y moverlo](arranque.md)

## Vídeos

- [Noviembre de 2020: el robot de pie y cayéndose al andar](https://www.youtube.com/watch?v=OqXJarZeiE4)
