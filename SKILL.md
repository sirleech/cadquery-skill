---
name: cadquery
description: Parametric CAD for 3D printing with CadQuery and the CQ-editor GUI on macOS. Use when setting up CadQuery, designing or changing a printable part in Python, exporting STL or STEP, troubleshooting CQ-editor, or starting a git repo for a CadQuery model.
---

# CadQuery on macOS

## Toolchain

| Piece | Version | Source |
|---|---|---|
| Miniforge (`mamba`) | any | `brew install --cask miniforge` |
| Python | 3.12 | conda-forge |
| CadQuery | 2.8.0 | conda-forge |
| CQ-editor (GUI) | 0.7.0 | pip, from its git tag |

Verified on Apple silicon, December 2026. Everything lives in a conda environment named
`cadquery`, so other environments are not touched.

Check first with `mamba env list`. If `cadquery` is missing, from the skill folder:

```bash
mamba env create -f templates/environment.yml
```

**Do not use `mamba install -c cadquery cq-editor=master`**, even though the CQ-editor
wiki suggests it. In December 2026 it pulled OCCT 8, and the GUI crashed at startup with
`AttributeError: ... 'Graphic3d_Camera' has no attribute 'Projection_Orthographic'`.
Keep the versions pinned; test the GUI after any upgrade.

## Running

```bash
mamba run -n cadquery python part.py      # export STL and STEP
mamba run -n cadquery cq-editor part.py   # GUI
```

When launching the GUI for someone, run it in the background with output to a log file,
then check that the process is alive and the log has no traceback. Warnings about
"frozen modules" are harmless. A running process does not show that the model rendered,
so ask the user what they see.

## Writing a part

Start from `templates/part.py`.

- Put the settings at the top, in mm, with a comment on each. If the part should scale as
  a whole, make one driving dimension the first variable and give the rest as percentages
  of it.
- Validate settings before building, and name the allowed range in the error. OpenCascade's
  own errors are hard to read.
- One file serves both uses: call `show_object` when it exists (CQ-editor), otherwise export.
- Put the bed face at Z=0.
- Export STL with `tolerance=0.01, angularTolerance=0.1`.

## Geometry notes

- Sphere with flats: intersect the sphere with a box of height `sqrt(d**2 - flat**2)`.
- Hole with a recess for a knot or screw head: `.cboreHole(hole, recess, depth)`.
- Rounding hard edges on a turned shape: `.faces("%PLANE").edges().fillet(r)`. This skips
  the seam edges of spheres and cylinders, which are not corners.
- A ledge filleted on both edges limits the radius to under half the ledge width.
- `BoundingBox()` can read slightly large (about 0.01 mm). Measure faces for exact checks.

## Checking a change

Run the script, then confirm:

1. `part.val().isValid()` is true and `part.solids().size()` is 1.
2. The dimensions that changed measure as intended (face areas and Z positions).
3. For parametric parts, small, default and large settings all build, and an out-of-range
   setting raises your own error.

Say what was not checked. A valid solid is not a test print.

## Printing

- Flat faces on the bed help adhesion.
- Overhangs past about 45 degrees from vertical may print rough.
- Open recesses upward so they need no support.
- Printed holes tend to come out small; allow about 0.2 to 0.4 mm of clearance.
- Report thin walls and rims the settings produce.

## CQ-editor behaviour

- F5 (or Fn+F5) renders. Drag to rotate.
- The Variables panel is read-only. Change values in the Editor panel.
- After editing a file outside the GUI, reopen it unless auto-reload is on. Saving the
  stale copy would overwrite the new one.
- Export: select the object, then Tools, Export as STL. Its default precision is 0.1 mm,
  coarser than the script's 0.01.
- Closing or killing the GUI can lose unsaved edits; do it only when asked to relaunch.

## Git strategy

One repo per part, on `main`.

- Track source only: the script, `README.md`, `environment.yml`, `.gitignore`
  (use `templates/gitignore`). STL, STEP and 3MF files are generated, so ignore them.
- Commit when the user asks, not after every change. Say when changes are uncommitted.
- Before each commit, read `git status` and `git diff`: the user may have edited values
  in the GUI.
- One commit per working change, with a message saying what changed in the part.
- Keep the README's list of settings in step with the script.
- Repos stay local until the user asks to publish. Before making one public, check the
  history for secrets and local paths, and tell the user that commit author names and
  emails become visible. A public repo has no reuse permission without a license.

```bash
git init -b main
git add .gitignore README.md part.py environment.yml
git commit -m "Add parametric part"
gh repo create NAME --public --source=. --remote=origin --push
```

## Example

[parrel-bead](https://github.com/sirleech/parrel-bead): a bead with flats, a through hole,
a knot recess and filleted edges, all sized from the hole diameter.
