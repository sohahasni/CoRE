# Four-Way Traffic Light Controller

A digital traffic light control system designed using **Verilog HDL**, simulated in **Xilinx Vivado**, and extended with a visual traffic intersection simulation using **Python and Pygame**.

##  Project Overview

This project focuses on designing and simulating a four-way traffic light controller using a Finite State Machine (FSM).
The controller manages traffic flow at a four-way intersection by coordinating traffic signals for North, South, East and West directions.
North and South operate together, while East and West operate together, ensuring that conflicting traffic directions do not receive green signals simultaneously.
The project combines digital logic design, functional verification and visual simulation to demonstrate how an FSM-based traffic control system works.

## Objectives

- Design an FSM-based four-way traffic light controller.
- Implement sequential and combinational logic using Verilog HDL.
- Verify state transitions through simulation and testbenches.
- Export simulation outputs for external visualization.
- Develop a graphical traffic intersection simulation using Python and Pygame.

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Verilog HDL | Digital controller design |
| Xilinx Vivado 2026.1 | RTL simulation and verification |
| XSim | Behavioral simulation |
| Python 3.15 | Visual simulation |
| Pygame CE | Graphical interface and animation |
| Git & GitHub | Version control |

## FSM Design

The controller consists of four states:

| State | North | South | East | West |
|---|---|---|---|---|
| NS_GREEN | Green | Green | Red | Red |
| NS_YELLOW | Yellow | Yellow | Red | Red |
| EW_GREEN | Red | Red | Green | Green |
| EW_YELLOW | Red | Red | Yellow | Yellow |

### State Transition Sequence

`NS_GREEN → NS_YELLOW → EW_GREEN → EW_YELLOW → NS_GREEN`

The FSM continuously repeats this sequence.

### Traffic Signal Encoding

| Signal | Binary Encoding |
|---|---|
| Green | `001` |
| Yellow | `010` |
| Red | `100` |

## System Architecture

```text
       Verilog HDL
            |
            v
    Traffic Light FSM
            |
            v
     Xilinx Vivado
            |
            v
     XSim Testbench
            |
            v
    Simulation Outputs
            |
            v
        CSV Export
            |
            v
      Python + Pygame
            |
            v
   Visual Traffic Simulation
```

## Verification

The Verilog controller is tested using a dedicated testbench.

The testbench checks:

- Traffic signal outputs.
- FSM state transitions.
- Reset operation.
- Coordination between North-South and East-West directions.
- Prevention of simultaneous green signals for conflicting directions.

Simulation outputs are being exported into CSV format for integration with the Python visualization.

## Visual Simulation

A 2D top-view traffic intersection is being developed using Python and Pygame CE.

**Implemented so far:**
- Four-way road layout.
- Lane markings and stop lines.
- Pedestrian crossings.
- Four traffic signal representations.

**In progress:**
- CSV-based integration with Verilog simulation outputs.
- Automatic traffic signal updates based on FSM outputs.

**Planned:**
- Animated vehicle movement.
- Vehicle stopping and movement based on traffic signals.
- Simulation playback controls.
- Real-time FSM state and simulation information panel.
---
## Simulation Result:
<img width="1076" height="399" alt="image" src="https://github.com/user-attachments/assets/98e71526-cbc0-4edf-a16f-06701bb0bc9b" />


## Future Improvements

- Configurable green and yellow durations.
- Animated traffic flow.
- Vehicle density-based signal control.
- Pedestrian crossing support.
- Emergency vehicle priority.
---

**Project Status:** Under Development 🚧

**Domain:** Digital Electronics | RTL Design | Computer-Based Simulation
