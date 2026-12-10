# Yellow robot: project status

A 3D-printed quadruped based on [elpimous's OpenQuad V2](https://github.com/elpimous/yellow_robot), running the spot_mini_mini control software. I built it in 2020 and picked it up again in December 2026.

## December 2026: walking in the air

<video controls muted playsinline preload="metadata" width="320" poster="img/air-walk-poster.jpg">
  <source src="video/air-walk-2026-12-10.mp4" type="video/mp4">
  <a href="video/air-walk-2026-12-10.mp4">Video: the robot walking in the air on its stand</a>
</video>

*10 December 2026. First run in six years, on a stand, with the updated code and the v4 leg dimensions.*

## November 2020: where the project stopped

<iframe width="560" height="315" style="max-width:100%" src="https://www.youtube-nocookie.com/embed/OqXJarZeiE4" title="Yellow robot, November 2020" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

*The robot stands, but tips forward as soon as it starts to walk. [Watch on YouTube](https://www.youtube.com/watch?v=OqXJarZeiE4).*

## Current status (10 December 2026)

| What | Status |
|---|---|
| Raspberry Pi, Teensy, servos and battery | Working after six years in storage |
| Code on the Pi | Updated to the latest version of this repo, with the v4 leg dimensions |
| Standing up | Works |
| Walking in the air (robot on a stand) | Works: trot gait, moves forward |
| Walking on the floor | **Not tested yet** |
| PS3 controller | Paired, but its battery was flat; needs charging |
| Simulation (URDF) | Three known faults, not fixed |

The problem that stopped the project in 2020 was the robot tipping forward when it started to walk. The floor test will show whether the corrected dimensions fix it.

## Next step

1. Charge the robot battery and the controller.
2. Floor test, holding the robot by its handle and taking short steps.
3. If it leans forward, adjust `com_offset` in `spot_params.yaml`, starting with `-0.02`.

## Log

- [10 December 2026: back to the project and first steps in the air](log/2026-12-10.md)

## Quick reference

- [The robot: parts, electronics and wiring](hardware.md)
- [How to start it and move it](startup.md)
