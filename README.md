# README Maker

A small Python command-line application that creates and safely updates `README.md` files for any project.

`README Maker` helps you generate a clean, structured README without having to maintain every section manually. It stores project metadata in a `.readme-config.json` file and updates only the managed README section, so your custom notes and manually written content are preserved.

---

## Why This Exists

Keeping a README up to date is easy to forget, especially when a project changes quickly. This tool gives you a repeatable way to:

- Create a README for a new project
- Update a README as the project evolves
- Preserve existing custom README content
- Automatically detect basic project details
- Reuse the same README workflow across many projects

It is especially useful for class projects, personal tools, hackathon apps, research code, CLI utilities, and early-stage software projects.

---

## Features

- Interactive README setup
- Safe README updates using managed markers
- Project metadata saved in `.readme-config.json`
- Automatic project name detection
- Basic tech stack detection
- Basic installation and usage detection
- Preview mode before updating
- Works with Python projects, Node projects, React projects, and general software projects
- Uses only the Python standard library

---

## How It Works

README Maker manages only the section between these markers:

```markdown
<!-- README-MAKER:START -->

Generated README content goes here.

<!-- README-MAKER:END -->
```

Anything outside that block is preserved.

This means you can safely add custom sections such as notes, screenshots, design decisions, research logs, or project-specific documentation outside the managed block.

---

## Requirements

Recommended:

- Python 3.11 or newer
- Python 3.12 preferred if available

No third-party packages are required.

---

## Installation

Clone this repository:

```bash
git clone https://github.com/YOUR-USERNAME/readme-maker.git
cd readme-maker
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Because the app currently uses only the Python standard library, there are no dependencies to install.

---

## Usage

### Create a README for the current project

Run this from inside the project folder you want to document:

```bash
python readme_app.py init
```

The app will ask you questions about your project, then create:

```text
README.md
.readme-config.json
```

---

### Update an existing README

If you already have a `.readme-config.json` file, run:

```bash
python readme_app.py update
```

This regenerates the managed README section from the saved config.

---

### Update interactively

To edit the saved config and then update the README:

```bash
python readme_app.py update --interactive
```

or:

```bash
python readme_app.py update -i
```

---

### Preview the generated README content

```bash
python readme_app.py preview
```

This prints the generated README section without writing to the file.

---

### Edit the config interactively

```bash
python readme_app.py config
```

This updates `.readme-config.json` without immediately rewriting the README.

---

## Using README Maker From Another Project

You can keep README Maker in one folder and use it on other projects.

Example on Windows:

```powershell
cd C:\Users\YourName\Documents\my-other-project
python C:\Users\YourName\Documents\readme-maker\readme_app.py init
```

Example on macOS or Linux:

```bash
cd ~/Documents/my-other-project
python ~/Documents/readme-maker/readme_app.py init
```

---

## Example Workflow

Create a new project:

```bash
mkdir my-new-project
cd my-new-project
```

Run README Maker:

```bash
python /path/to/readme-maker/readme_app.py init
```

Later, after adding new features:

```bash
python /path/to/readme-maker/readme_app.py update -i
```

Preview before committing:

```bash
python /path/to/readme-maker/readme_app.py preview
```

Then commit your changes:

```bash
git add README.md .readme-config.json
git commit -m "Update README"
```

---

## Generated Config File

README Maker stores project metadata in `.readme-config.json`.

Example:

```json
{
  "project_name": "README Maker",
  "description": "A Python CLI tool that creates and safely updates README.md files for any project.",
  "status": "In development",
  "features": [
    "Interactive README generation",
    "Safe managed-section updates",
    "Reusable config file"
  ],
  "tech_stack": [
    "Python"
  ],
  "installation": [
    "Create a virtual environment:",
    "```bash\npython -m venv .venv\n```",
    "Activate the virtual environment:",
    "```bash\nsource .venv/bin/activate\n```"
  ],
  "usage": [
    "Run the app:",
    "```bash\npython readme_app.py init\n```"
  ],
  "project_structure": [
    "`readme_app.py` - Main CLI application.",
    "`.readme-config.json` - Project README configuration.",
    "`README.md` - Generated and manually editable project documentation."
  ],
  "roadmap": [
    "Add template support",
    "Add Git integration",
    "Add automatic changelog generation"
  ],
  "author": "Your Name",
  "license": "MIT"
}
```

You can edit this file directly, then run:

```bash
python readme_app.py update
```

---

## Project Structure

```text
readme-maker/
├── readme_app.py          # Main Python CLI application
├── README.md              # Project documentation
├── .readme-config.json    # Optional generated config file
└── .venv/                 # Optional local virtual environment
```

---

## Commands

| Command | Description |
| --- | --- |
| `python readme_app.py init` | Create a config and README interactively |
| `python readme_app.py update` | Update README from saved config |
| `python readme_app.py update -i` | Edit config interactively, then update README |
| `python readme_app.py preview` | Preview generated README content |
| `python readme_app.py config` | Edit `.readme-config.json` interactively |

---

## Safety Behavior

README Maker is designed to avoid destroying existing documentation.

If a README already contains a managed section, only that section is replaced.

If a README exists but does not have README Maker markers, the old README content is preserved below the generated content under a notes section.

This makes the tool safe to use on existing projects, not just new ones.

---

## Current Limitations

README Maker is intentionally simple. Current limitations include:

- No package installation command yet
- No global CLI command yet
- No template selection yet
- No automatic parsing of every possible framework
- No automatic changelog generation
- Project summaries still require a manual description

These are good candidates for future improvements.

---

## Roadmap

Possible future features:

- Installable CLI command such as `readme-maker init`
- Template support for Python, React, Next.js, Flask, research, and class projects
- Automatic project tree generation
- Git-aware changelog updates
- Optional `watch` mode for automatic updates
- Rich terminal UI
- Better framework detection
- README quality checks
- Export to Markdown, HTML, or PDF

---

## Contributing

Contributions are welcome.

Good first improvements include:

- Adding more framework detectors
- Improving README templates
- Adding tests
- Adding a proper Python package structure
- Adding command aliases
- Improving Windows/macOS/Linux compatibility

---

## License

This project is licensed under the MIT License.

---

## Author

Created by Rohan Sachdeva.
