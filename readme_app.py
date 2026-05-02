#!/usr/bin/env python3

import argparse
import json
import os
from pathlib import Path
from datetime import datetime


CONFIG_FILE = ".readme-config.json"
README_FILE = "README.md"

START_MARKER = "<!-- README-MAKER:START -->"
END_MARKER = "<!-- README-MAKER:END -->"


DEFAULT_CONFIG = {
    "project_name": "",
    "description": "",
    "status": "In development",
    "features": [],
    "tech_stack": [],
    "installation": [],
    "usage": [],
    "project_structure": [],
    "roadmap": [],
    "author": "",
    "license": "MIT",
}


def project_root() -> Path:
    return Path.cwd()


def load_config(root: Path) -> dict:
    config_path = root / CONFIG_FILE

    if not config_path.exists():
        return DEFAULT_CONFIG.copy()

    with config_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    config = DEFAULT_CONFIG.copy()
    config.update(data)
    return config


def save_config(root: Path, config: dict) -> None:
    config_path = root / CONFIG_FILE

    with config_path.open("w", encoding="utf-8") as f:
        json.dump(config, f, indent=2)


def ask(prompt: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    value = input(f"{prompt}{suffix}: ").strip()
    return value if value else default


def ask_list(prompt: str, existing=None) -> list[str]:
    existing = existing or []

    print(f"\n{prompt}")
    print("Enter one item per line. Press Enter on an empty line when done.")

    if existing:
        print("Current values:")
        for item in existing:
            print(f"  - {item}")

    items = []
    while True:
        item = input("> ").strip()
        if not item:
            break
        items.append(item)

    return items if items else existing


def detect_project_name(root: Path) -> str:
    return root.name.replace("-", " ").replace("_", " ").title()


def detect_tech_stack(root: Path) -> list[str]:
    detected = []

    files = {p.name for p in root.iterdir() if p.is_file()}

    if "package.json" in files:
        detected.append("Node.js / JavaScript")
    if "requirements.txt" in files or "pyproject.toml" in files:
        detected.append("Python")
    if "vite.config.js" in files or "vite.config.ts" in files:
        detected.append("Vite")
    if "next.config.js" in files or "next.config.ts" in files:
        detected.append("Next.js")
    if "Dockerfile" in files:
        detected.append("Docker")
    if ".env.example" in files:
        detected.append("Environment variables")

    return detected


def detect_installation_steps(root: Path) -> list[str]:
    files = {p.name for p in root.iterdir() if p.is_file()}

    if "requirements.txt" in files:
        return [
            "Create a virtual environment:",
            "```bash\npython -m venv .venv\n```",
            "Activate the virtual environment:",
            "```bash\n# Windows\n.venv\\Scripts\\activate\n\n# macOS/Linux\nsource .venv/bin/activate\n```",
            "Install dependencies:",
            "```bash\npip install -r requirements.txt\n```",
        ]

    if "pyproject.toml" in files:
        return [
            "Install dependencies:",
            "```bash\npip install -e .\n```",
        ]

    if "package.json" in files:
        return [
            "Install dependencies:",
            "```bash\nnpm install\n```",
        ]

    return [
        "Clone the repository.",
        "Install any required dependencies.",
        "Run the application using the usage instructions below.",
    ]


def detect_usage_steps(root: Path) -> list[str]:
    files = {p.name for p in root.iterdir() if p.is_file()}

    if "main.py" in files:
        return [
            "Run the application:",
            "```bash\npython main.py\n```",
        ]

    if "app.py" in files:
        return [
            "Run the application:",
            "```bash\npython app.py\n```",
        ]

    if "package.json" in files:
        return [
            "Start the development server:",
            "```bash\nnpm run dev\n```",
        ]

    return [
        "Run the main application command for this project.",
    ]


def detect_project_structure(root: Path) -> list[str]:
    important_names = [
        "src",
        "app",
        "components",
        "data",
        "scripts",
        "tests",
        "docs",
        "public",
        "backend",
        "frontend",
    ]

    structure = []

    for name in important_names:
        path = root / name
        if path.exists() and path.is_dir():
            structure.append(f"`{name}/` - Project directory for {name.replace('_', ' ')} files.")

    for filename in ["main.py", "app.py", "requirements.txt", "package.json", "pyproject.toml"]:
        path = root / filename
        if path.exists():
            structure.append(f"`{filename}` - Project file.")

    return structure


def markdown_list(items: list[str]) -> str:
    if not items:
        return "- TODO"

    return "\n".join(f"- {item}" for item in items)


def markdown_steps(items: list[str]) -> str:
    if not items:
        return "TODO"

    return "\n\n".join(items)


def generate_managed_readme(config: dict) -> str:
    updated = datetime.now().strftime("%Y-%m-%d")

    project_name = config["project_name"] or "Untitled Project"
    description = config["description"] or "TODO: Add a short project description."

    return f"""{START_MARKER}

# {project_name}

{description}

## Status

**{config["status"]}**

## Features

{markdown_list(config["features"])}

## Tech Stack

{markdown_list(config["tech_stack"])}

## Installation

{markdown_steps(config["installation"])}

## Usage

{markdown_steps(config["usage"])}

## Project Structure

{markdown_list(config["project_structure"])}

## Roadmap

{markdown_list(config["roadmap"])}

## Author

{config["author"] or "TODO"}

## License

This project is licensed under the {config["license"]} License.

---

_Last updated: {updated}_

{END_MARKER}
"""


def update_existing_readme(existing: str, managed: str) -> str:
    if START_MARKER in existing and END_MARKER in existing:
        before = existing.split(START_MARKER)[0].rstrip()
        after = existing.split(END_MARKER)[1].lstrip()
        return f"{before}\n\n{managed}\n{after}".strip() + "\n"

    if existing.strip():
        return f"{managed}\n\n---\n\n## Notes\n\nThe previous README content was preserved below.\n\n{existing.strip()}\n"

    return managed.strip() + "\n"


def interactive_config(root: Path, config: dict) -> dict:
    print("\nREADME Maker Setup")
    print("===================")

    detected_name = config["project_name"] or detect_project_name(root)
    detected_stack = config["tech_stack"] or detect_tech_stack(root)
    detected_install = config["installation"] or detect_installation_steps(root)
    detected_usage = config["usage"] or detect_usage_steps(root)
    detected_structure = config["project_structure"] or detect_project_structure(root)

    config["project_name"] = ask("Project name", detected_name)
    config["description"] = ask("Short description", config["description"])
    config["status"] = ask("Project status", config["status"])

    config["features"] = ask_list("Main features", config["features"])
    config["tech_stack"] = ask_list("Tech stack", detected_stack)
    config["installation"] = ask_list("Installation steps", detected_install)
    config["usage"] = ask_list("Usage instructions", detected_usage)
    config["project_structure"] = ask_list("Project structure notes", detected_structure)
    config["roadmap"] = ask_list("Roadmap / future improvements", config["roadmap"])

    config["author"] = ask("Author", config["author"])
    config["license"] = ask("License", config["license"])

    return config


def command_init(args) -> None:
    root = project_root()
    config = load_config(root)

    if not config["project_name"]:
        config["project_name"] = detect_project_name(root)

    if not config["tech_stack"]:
        config["tech_stack"] = detect_tech_stack(root)

    if not config["installation"]:
        config["installation"] = detect_installation_steps(root)

    if not config["usage"]:
        config["usage"] = detect_usage_steps(root)

    if not config["project_structure"]:
        config["project_structure"] = detect_project_structure(root)

    config = interactive_config(root, config)
    save_config(root, config)

    readme_path = root / README_FILE
    existing = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""

    managed = generate_managed_readme(config)
    updated = update_existing_readme(existing, managed)

    readme_path.write_text(updated, encoding="utf-8")

    print(f"\nCreated/updated {readme_path}")


def command_update(args) -> None:
    root = project_root()
    config = load_config(root)

    if args.interactive:
        config = interactive_config(root, config)
        save_config(root, config)

    readme_path = root / README_FILE
    existing = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""

    managed = generate_managed_readme(config)
    updated = update_existing_readme(existing, managed)

    readme_path.write_text(updated, encoding="utf-8")

    print(f"Updated {readme_path}")


def command_preview(args) -> None:
    root = project_root()
    config = load_config(root)
    managed = generate_managed_readme(config)

    print("\nREADME Preview")
    print("==============\n")
    print(managed)


def command_config(args) -> None:
    root = project_root()
    config = load_config(root)
    config = interactive_config(root, config)
    save_config(root, config)

    print(f"\nSaved configuration to {root / CONFIG_FILE}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create and update README.md files for any project."
    )

    subparsers = parser.add_subparsers(dest="command")

    init_parser = subparsers.add_parser("init", help="Create README.md and config interactively.")
    init_parser.set_defaults(func=command_init)

    update_parser = subparsers.add_parser("update", help="Update README.md from saved config.")
    update_parser.add_argument(
        "-i",
        "--interactive",
        action="store_true",
        help="Edit config interactively before updating README.md.",
    )
    update_parser.set_defaults(func=command_update)

    preview_parser = subparsers.add_parser("preview", help="Preview generated README content.")
    preview_parser.set_defaults(func=command_preview)

    config_parser = subparsers.add_parser("config", help="Edit .readme-config.json interactively.")
    config_parser.set_defaults(func=command_config)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    args.func(args)


if __name__ == "__main__":
    main()