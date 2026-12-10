---
title: Yellow robot
---

<section class="hero">
  <p class="eyebrow">Project status · 10 December 2026</p>
  <h1>A 3D-printed quadruped, <span>walking again</span> after six years.</h1>
  <p class="lede">Built in 2020 on elpimous's OpenQuad V2 with the spot_mini_mini control software, then left on a shelf when it kept tipping forward. Picked up again in December 2026.</p>
</section>

<div class="videos">
  <figure>
    <video controls muted playsinline preload="metadata" poster="img/air-walk-poster.jpg">
      <source src="video/air-walk-2026-12-10.mp4" type="video/mp4">
      <a href="video/air-walk-2026-12-10.mp4">Video: the robot walking in the air on its stand</a>
    </video>
    <figcaption><span class="tag now">December 2026</span><b>Walking in the air</b>First run in six years, on a stand, with the updated code and the v4 leg dimensions.</figcaption>
  </figure>
  <div class="stack">
    <figure>
      <iframe src="https://www.youtube-nocookie.com/embed/OqXJarZeiE4" title="Yellow robot, November 2020" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
      <figcaption><span class="tag">November 2020</span><b>Where the project stopped</b>The robot stands, but tips forward as soon as it starts to walk. <a href="https://www.youtube.com/watch?v=OqXJarZeiE4">Watch on YouTube</a>.</figcaption>
    </figure>
    <figure>
      <img src="img/robot-on-stand-side.jpg" alt="The robot on its test stand, legs in the air" loading="lazy">
      <figcaption><span class="tag">The robot today</span><b>OpenQuad v2 body, v4 legs</b>Raspberry Pi 3, a Teensy and twelve servos. <a href="hardware.html">Parts and wiring</a>.</figcaption>
    </figure>
  </div>
</div>

## Current status

<ul class="status">
  <li><b>Raspberry Pi, Teensy, servos and battery</b><span class="pill ok">Working</span><small>All of it came back to life after six years in storage.</small></li>
  <li><b>Code on the Pi</b><span class="pill ok">Updated</span><small>Latest version of this repo, with the v4 leg dimensions.</small></li>
  <li><b>Standing up</b><span class="pill ok">Working</span></li>
  <li><b>Walking in the air</b><span class="pill ok">Working</span><small>Trot gait on a stand; the feet sweep backwards, so it moves forward.</small></li>
  <li><b>Walking on the floor</b><span class="pill wait">Not tested yet</span><small>The test that will show whether it still tips forward.</small></li>
  <li><b>PS3 controller</b><span class="pill wait">Needs charging</span><small>Paired with the Pi, but its battery was flat.</small></li>
  <li><b>Simulation (URDF)</b><span class="pill bad">3 known faults</span><small>They only affect the pybullet model, not the real robot.</small></li>
</ul>

The problem that stopped the project in 2020 was the robot tipping forward when it started to walk. The floor test will show whether the corrected dimensions fix it.

## Next step

1. Charge the robot battery and the controller.
2. Floor test, holding the robot by its handle and taking short steps.
3. If it leans forward, adjust `com_offset` in `spot_params.yaml`, starting with `-0.02`.

## Read more

<div class="cards">
  <a class="card" href="log/2026-12-10.html"><small>Log · 10 Dec 2026</small><b>Back to the project</b><span>What was on the Pi, which legs it has, the corrected dimensions and the first steps in the air.</span></a>
  <a class="card" href="hardware.html"><small>Reference</small><b>Parts, electronics and wiring</b><span>Printed parts, leg dimensions, power branches and how the Pi talks to the controller board.</span></a>
  <a class="card" href="startup.html"><small>Reference</small><b>How to start it and move it</b><span>With the PS3 controller or straight from the terminal, and where each setting lives.</span></a>
</div>
