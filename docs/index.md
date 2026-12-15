---
title: Yellow robot
---

<section class="hero">
  <p class="eyebrow">Project status · 15 December 2026</p>
  <h1>A 3D-printed quadruped, <span>walking again</span> after six years.</h1>
  <p class="lede">Built in 2020 on elpimous's OpenQuad V2 with the spot_mini_mini control software, then left on a shelf when it kept tipping forward. Picked up again in December 2026.</p>
</section>

<div class="videos">
  <figure>
    <video controls muted playsinline preload="metadata" poster="img/forward-walk-home-poster-2026-12-13.jpg">
      <source src="video/forward-walk-home-2026-12-13.mp4" type="video/mp4">
      <a href="video/forward-walk-home-2026-12-13.mp4">Video: the robot walking forward on the floor, from the front and the side</a>
    </video>
    <figcaption><span class="tag now">December 2026</span><b>Walking on the floor</b>Walking forward across the room, seen from the front and the side, after repairing three torn knee cables and recalibrating every joint. <a href="log/2026-12-13.html">How it got there</a>.</figcaption>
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

<div class="videos pair">
  <figure>
    <iframe src="https://www.youtube-nocookie.com/embed/077oHuTYNhI" title="Yellow robot walking again, December 2026" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
    <figcaption><span class="tag now">December 2026</span><b>Walking again</b>Forward and backward on the floor, from the front and the side. <a href="https://www.youtube.com/watch?v=077oHuTYNhI">Watch on YouTube</a>.</figcaption>
  </figure>
  <figure>
    <video controls muted playsinline preload="metadata" poster="img/body-moves-poster-2026-12-15.jpg">
      <source src="video/body-moves-2026-12-15.mp4" type="video/mp4">
      <a href="video/body-moves-2026-12-15.mp4">Video: the robot tilting, lowering and raising its body, driven with the PS3 controller</a>
    </video>
    <figcaption><span class="tag now">December 2026</span><b>Driven with the controller</b>Tilting, lowering and raising the body from the PS3 pad, with smoothed moves. <a href="log/2026-12-15.html">Log</a>.</figcaption>
  </figure>
</div>

## How it goes together

<video controls muted playsinline preload="metadata" poster="img/robot-assembly-poster.jpg">
  <source src="video/robot-assembly.mp4" type="video/mp4">
  <a href="video/robot-assembly.mp4">Video: the printed parts and servos of the robot coming together</a>
</video>

*Every printed part and all twelve servos, rendered from the STL files in this repo. The [hardware page](hardware.html) has the exploded views, with the parts of one leg named.*

## Current status

<ul class="status">
  <li><b>Raspberry Pi, Teensy, servos and battery</b><span class="pill ok">Working</span><small>All of it came back to life after six years in storage.</small></li>
  <li><b>Code on the Pi</b><span class="pill ok">Updated</span><small>Latest version of this repo, with the v4 leg dimensions.</small></li>
  <li><b>Standing up</b><span class="pill ok">Working</span></li>
  <li><b>Walking in the air</b><span class="pill ok">Working</span><small>Trot gait on a stand; the feet sweep backwards, so it moves forward.</small></li>
  <li><b>Walking forward on the floor</b><span class="pill ok">Working</span><small>Across the room, after repairing three torn knee cables and recalibrating every joint.</small></li>
  <li><b>Walking straight</b><span class="pill wait">Mostly</span><small>Goes fairly straight with a charged battery; a slight drift can come back as the battery runs down.</small></li>
  <li><b>Walking backward</b><span class="pill ok">Working</span><small>The balance point now moves with the walking direction.</small></li>
  <li><b>PS3 controller</b><span class="pill ok">Working</span><small>Drives forward and backward, tilts and raises the body smoothly. Keep forward speed moderate.</small></li>
  <li><b>Turning</b><span class="pill bad">Not working</span><small>The turn command is far too small at this loop rate; a larger one made the feet slip in place. <a href="log/2026-12-15.html">Details</a>.</small></li>
  <li><b>Simulation (URDF)</b><span class="pill bad">3 known faults</span><small>They only affect the pybullet model, not the real robot.</small></li>
</ul>

The problem that stopped the project in 2020 was the robot tipping forward when it started to walk. With the corrected dimensions and the balance tuned it no longer does. The robot weighs 3.05 kg, which leaves its servos little margin: one centimetre of foot position decides between walking and falling.

## Next step

1. Inspect the front-left leg: it folds further than the other three and steps longer.
2. Check it against the perpendicular calibration pose and recalibrate that servo if needed.
3. Find a balance for walking backward.

## Read more

<div class="cards">
  <a class="card" href="log/2026-12-15.html"><small>Log · 15 Dec 2026</small><b>Driving with the controller</b><span>Smooth body tilt and height, why turning does not work, and the end of the ROS Melodic version.</span></a>
  <a class="card" href="log/2026-12-13.html"><small>Log · 12–13 Dec 2026</small><b>Broken cables and a forward walk</b><span>Three torn knee cables, a hand calibration flashed into the Teensy, the stance width and a centre of mass offset that follows the walking direction.</span></a>
  <a class="card" href="log/2026-12-11.html"><small>Log · 11 Dec 2026</small><b>First steps on the floor</b><span>Falls in both directions, the weight problem, the settings that made it walk and why it curves right.</span></a>
  <a class="card" href="log/2026-12-10.html"><small>Log · 10 Dec 2026</small><b>Back to the project</b><span>What was on the Pi, which legs it has, the corrected dimensions and the first steps in the air.</span></a>
  <a class="card" href="hardware.html"><small>Reference</small><b>Parts, electronics and wiring</b><span>Printed parts, leg dimensions, power branches and how the Pi talks to the controller board.</span></a>
  <a class="card" href="startup.html"><small>Reference</small><b>How to start it and move it</b><span>With the PS3 controller or straight from the terminal, and where each setting lives.</span></a>
</div>
