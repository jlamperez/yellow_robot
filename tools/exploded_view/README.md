# Exploded views

Blender scripts that build the robot from the STL files in this repo and render it assembled, exploded, or coming together.

- `leg.py` builds one v4 leg with its three servos and the belt. Part positions come from the simulation meshes in `mini_ros/yellow_stl` and the joints in `yellow_spot.urdf.xacro`.
- `scene.py` holds the shared materials, lights and camera framing.
- `render.py` renders one leg; `robot.py` renders the whole robot.
- `label.py` writes the part names over the exploded leg (needs Pillow).

Tested with Blender 5.3. Renders use Cycles on the GPU and come out with a transparent background.

```bash
# exploded leg, then the same image with part names
FILL=0.70 blender -b --factory-startup --python render.py -- 1 leg.png 2400 1300 160
python label.py leg.png leg.json leg_labelled.jpg

# whole robot: 0 = assembled, 1 = exploded
blender -b --factory-startup --python robot.py -- 0 robot.png 2400 1500 128

# animation frames (parts come together, then the camera turns)
ANIM=frames blender -b --factory-startup --python robot.py -- 1 x 1280 720 48
ffmpeg -f lavfi -i color=white:s=1280x720:r=24 -framerate 24 -i frames/f%04d.png \
  -filter_complex "[0][1]overlay=shortest=1" -c:v libx264 -pix_fmt yuv420p out.mp4
```

Not modelled: screws, brass inserts, bearings and the electronics. The belt is generated from the pulley positions.
