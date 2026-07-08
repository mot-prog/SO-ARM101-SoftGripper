# Assembly and Mechanical Setup (SO-101)

**Assembly instruction** : https://huggingface.co/docs/lerobot/so101
**cad :** [3d model](../../cad/Individual_so101_parts/) or In the [SO-arm100 repo](https://github.com/TheRobotStudio/SO-ARM100)

This document covers the physical assembly of the SO-101 Leader and Follower arms, including 3D printing tolerances and wiring.

## 3D Printing & Tolerances

> 30_06.md, 03_07.md

- **Print Strategy:** It is highly recommended to print parts piece by piece on the build plate to optimize supports (be aware of the direction in which the structure is intended to be built).
- **Shrinkage:** Parts printed in PLA (even on high-end machines like Prusa Core One) tend to shrink slightly compared to injected plastics.
- **Assembly Force:** You may need to use a hammer, a vise (priotize this for the motors safety), or a cutter to shave down screw threads to fit the motors into the 3D-printed housing.

## Leader vs. Follower Motors

> 03_07.md

- **Identification:** Leader motors have a specific label and turn very easily by hand. Follower motors are stiff and almost impossible to turn manually.
- **CRITICAL:** Do NOT mix Leader and Follower motors. If you build the arms with the wrong motors, you will have to completely disassemble them.

## Wiring and Motor IDs

> 03_07.md

- **Pre-wiring:** Pre-mount the cables on the motors _before_ inserting them into the structure. They are very difficult to plug/unplug once the plastic casing is closed.
- **ID Chaining:** The LeRobot configuration expects the motor IDs to be daisy-chained from **6 down to 1** (not 1 to 6). Ensure your serial bus is connected in reverse order to match the software configuration.
