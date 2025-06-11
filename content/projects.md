---
title: Projects
author: Vincent Marias
date: 06/09/2025
---

## Some of my projects (see the rest [here](https://git.gay/qtf0x/)!) {class="article-title"}

### [VixEn](https://git.gay/qtf0x/vixen/) 🦊

A physically-based, real-time 3D rendering engine built from scratch using
Vulkan.

- Proper PBR lighting and materials pipeline
- HDR image-based lighting (generates all LUTs on the fly, using compute
  shaders, from Radiance HDR images)
- Vulkan abstraction layer API for managing host and device data structures
- Immediate-mode graphical user interface using [Dear
  ImGui](https://github.com/ocornut/imgui/)
- Supports importing scenes in the glTF 2.0 format

![Screenshot of running application window. Rendering controls are displayed to
the user along the side and bottom, and a viewport window shows the rendered
scene. In it, a sci-fi helmet with shiny metal and dull non-metal parts is
displayed, reflecting ambient and direct light from its
environment.](images/vixen.png "VixEn rendering engine")\

Importantly, I __taught myself__ Vulkan, physically-based shading, and modern
C++ using this project, and it's still very much under development 🚧.

---

### [Tuba Discordia](https://git.gay/qtf0x/tuba-discordia/) 🎺

A 2D metroidvania platformer game inspired by Hollow Knight. Built by myself
and [Daniel Valencia](https://github.com/ndanielvalencia/) for a game
development class.

- Uses the popular [GameMaker](https://gamemaker.io/en/) engine, Daniel's
  artwork, and our combined programming efforts
- Custom "trumpet-based" physics and collision detection designed to inspire
  equal parts whimsy and frustration >:3
- Fully agile-driven team development process (task board, backlogs, standups,
  design documents, etc.)
    - Who needs a scrum master? All the votes are 50/50 anyway...
- Conducted playtests and integrated user feedback in level design
- Demo contains __four playable levels__ with secrets and enemies!

Link to the trailer:
[YouTube](https://youtu.be/rXJvjtzOWkc?si=gNXBZXh-NW_Guhj9)

![Screenshot of running game. It displays a pixelated platformer game with cute
nutcracker-style character jumping in the air for coins.](images/tuba1.png
"Tuba Discordia")\

![Screenshot of running game. It displays a pixelated platformer game with cute
nutcracker-style character jumping in the air and shooting a trumpet at a
flying enemy.](images/tuba2.png "Tuba Discordia")\

---

### [Nand to Tetris](https://git.gay/qtf0x/nand2tetris/) 🖥️

Following the book [_The Elements of Computing
Systems_](https://www.nand2tetris.org/), I built a full computer emulator from
the ground up. Starting with nothing but NAND gates, I designed adders,
multiplexors, memory, an ALU, and a CPU. From there, I wrote an assembler, an
emulator and translator for a stack-based virtual machine, and a compiler for a
high-level language whose grammar was given in the book.

![top-down photograph of white tabletop. the chip specification for a
multiplexor is shown printed out on a piece of paper next to a series of logic
gates, such as NAND, OR, and AND, strung together by lines drawn on the
table.](images/nand2tetris.png "Nand to Tetris")\

---

### Dead-simple ray tracer 🔆

For this assignment, I implemented a basic ray tracer in OpenGL. I first
calculate and emit a camera ray for each pixel of the image, through an image
plane just in front of the camera. This basically consists of recalculating the
perspective projection, but we don't need to worry about the entire viewing
volume, just the near clipping plane (which corresponds to the aforementioned
image plane). Each of these camera rays is sent into the scene, and I wrote
methods to determine when one of them intersects an object in the scene. For
this purpose, there are only spheres and planes in the scene, because these are
easy to do an intersection test with (the math is not exactly simple, but is
straightforward). When a camera ray intersects an object, a couple of things
happen:

A shadow ray is spawned, pointing from the intersection point to the light
source (or one shadow ray for each of the light sources when there are more
than one). This shadow ray is cast out in said direction, and tested for
intersections against any other objects in the scene. If an intersection is
found, that point is in shadow, so it is colored with only the ambient
calculation from the Phong Reflectance Model.

If the material the camera ray has bounced off of is reflective, then a
reflection ray is spawned, pointing from the intersection point along the
reflection vector at that point. This ray bounces around the scene 10 times,
recursively applying the Phong Reflectance Model to any point it intersects.

Once the color for each pixel is determined, it is written to a buffer and
displayed as an image covering the screen. 

![Screenshot of running application. Shows a rendered view of three
different-colored reflective spheres casting reflections and shadows onto each
other and the ground.](images/ray-tracer.png)\

---

### Monte-Carlo path tracer 🪩

Naive monte-carlo path tracer on the GPU. Uses OpenGL 4.

Don't mind the grainy screenshot - I had to run it on my laptop (who wants 0.5
fps?) and couldnt't be bothered to wait for more frames to accumulate.

![Screenshot of running application. Shows a rendered view of the classic
"Cornell box" with three different-colored spheres in it. The view is grainy
and pixelated.](images/path-tracer.png)\

---

### [Gob User Interface](https://git.gay/qtf0x/gob/) ⛏️

Myself and a team of other Mines students wrote an 

> "Ansys Fluent multiphase fluid simulation plugin for mapping volumetric
> strain increment and explosive gas zones within panels of gob from
> underground longwall coal and trona mining."

Say that three times fast. It's written in C using Scheme macros, which should
be enough to scare you away, probably.
