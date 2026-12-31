# Maintaining the print list

Add a folder on `main` for each new print. Include at least one STL, 3MF, STEP/STP, OpenSCAD, OBJ, Fusion F3D or FreeCAD FCStd model. A top-level project can start with a model alone. A nested project needs its own `README.md`, as in `zorro-lan-ide-cp/ethernet-bezel-spacers/`. Keep sizes, revisions and source files together, with subfolders such as `stl/` and `source/` sharing the project README.

Start the project README with a short heading and a paragraph explaining where the part fits. Add a local `Preview.png`, `Preview.jpg` or `Preview.webp` up to 8 MB. A local README illustration also works. Missing pictures do not prevent a listing.

[Refresh print project list](https://github.com/HoodPaul/amiga-3d-prints/actions/workflows/print-projects.yml) runs after pushes to `main` and checks again every six hours. It commits only changes between the two project markers in the [main README](../../README.md). Removing the last model removes the entry. To refresh manually, select **Run workflow** on `main`.

New projects appear automatically. A matching folder name or heading puts them under Amiga 1200 Tower, Amiga 2000 Focus G, Amiga 4000 or Zorro LAN IDE CP. Other designs go under **Other Amiga parts**. To specify a group, short name or fit note, add the folder to [captions.json](captions.json). Use plain text and keep the existing group IDs. Listed captions come first, followed by newly discovered projects in folder order.

The [website](https://hoodpaul.github.io/amiga-builds/designs.html#printed-parts) reads the first two table columns. The [profile](https://github.com/HoodPaul#printed-parts-and-repairs) reads the website catalogue. Each refreshes separately. Keep the project name and relative folder link in the first column, and the description in the second.

For local checks, use Node.js 22 or newer from the repository root. The generator reads the committed Git tree.

```sh
node --test .github/project-list/update.test.cjs
node .github/project-list/update.cjs
git diff -- README.md
```
