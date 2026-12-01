# AI for QEC Knowledge Graph (28-Paper Reading Order)

An interactive, zero-dependency HTML knowledge dependency graph for **AI for Quantum Error Correction (AI for QEC)** built around the principle **"QEC Problem drives AI (AI is a tool)"**.

## Live Interactive Graph (GitHub Pages)

Once GitHub Pages is enabled for the `main` branch (`Settings -> Pages -> Deploy from a branch -> main / (root)`), open:

- **https://btl-ks.github.io/quantum-papers/**

## Features

- **Dual Layouts**: Switch between **Knowledge Star Graph** (force-directed physics) and **Stage 1 → 5 Prerequisite DAG** (strict topological reading order `#01` → `#28` + 4 anchors).
- **Dependency Highlighting**: Click any paper node to highlight upstream prerequisites and downstream unlocked papers, along with reading guidance and evidence-boundary caveats.
- **3 Research Track Filters**: Highlight the shortest prerequisite chain for three focused AI-for-QEC research tracks.
- **Reading Progress Tracker**: Local browser (`localStorage`) read-state checkboxes and light/dark theme toggle.
- **Zero External Dependencies**: Pure inline HTML, CSS, and JavaScript (`index.html`), works fully offline as well.
