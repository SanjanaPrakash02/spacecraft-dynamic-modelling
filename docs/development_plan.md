# Frontend Development Plan

## Stage 1 — Block editor prototype
- [x] Tkinter application window
- [x] Block Library panel
- [x] Drag Sum block into workspace
- [x] Move blocks in workspace
- [x] Configure Sum input count
- [x] Draw N input ports and one output port

## Stage 2 — Model editing
- [ ] Add Constant block and editable value
- [ ] Add connection/wire drawing between output and input ports
- [ ] Validate connection rules
- [ ] Add block selection, deletion, and save/load model

## Stage 3 — Backend integration
- [ ] Agree on a stable data format with the existing C++ backend
- [ ] Serialize the frontend model into that format
- [ ] Add a Run action that invokes the approved backend interface
- [ ] Display simulation results and diagnostics

## Architecture rule

The frontend should store block type, position, configuration, and connections as model data. Drawing on the Tkinter Canvas should be a view of that data, not the simulation engine itself.

The C++ simulation/backend remains separate and authoritative. Do not duplicate its calculations in the GUI.
