#!/usr/bin/env python3

import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path


@dataclass
class ConfigLink:
    source: Path
    target: Path
    override: bool


def create_link(config: ConfigLink) -> None:
    source = config.source
    target = config.target
    if target.is_symlink():
        print(f"Found: {target}")
        return
    if target.is_dir():
        if not config.override:
            print(f"Warning: Directory already exists: {target}")
            return
        shutil.rmtree(target)
    elif target.exists():
        if not config.override:
            print(f"Warning: Target already exists: {target}")
            return
        target.unlink()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.symlink_to(source)
    print(f"Create: {source} -> {target}")


def install_service(source: Path, service: str) -> None:
    source = Path(source).expanduser().resolve()
    target = Path("~/.local/bin").expanduser() / source.name
    if not source.is_file():
        raise FileNotFoundError(source)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)
    target.chmod(0o755)
    result = subprocess.run(["systemctl", "--user", "is-active", service], capture_output=True)
    if result.returncode == 0:
        subprocess.run(["systemctl", "--user", "restart", service], check=True)
        print(f"Restart: {service}")
    else:
        subprocess.run(["systemctl", "--user", "enable", "--now", service], check=True)
        print(f"Enable: {service}")

def main():
    home = Path.home()
    repo = Path.cwd()
    config_links = [
        ConfigLink(source=repo / "home/mako", target=home / ".config/mako", override=True),
        ConfigLink(source=repo / "home/wofi", target=home / ".config/wofi", override=True),
        ConfigLink(source=repo / "home/helix", target=home / ".config/helix", override=True),
        ConfigLink(source=repo / "home/wezterm", target=home / ".config/wezterm", override=True),
        ConfigLink(source=repo / "home/fish", target=home / ".config/fish", override=True),
        ConfigLink(source=repo / "home/sway", target=home / ".config/sway", override=True),
        ConfigLink(source=repo / "home/waybar", target=home / ".config/waybar", override=True),
        # ConfigLink(source=repo / "home/sirula", target=home / ".config/sirula", override=True),
        # ConfigLink(source=repo / "home/rofi", target=home / ".config/rofi", override=True),
        # ConfigLink(source=repo / "home/fuzzel", target=home / ".config/fuzzel", override=True),
        ConfigLink(source=repo / "home/mako", target=home / ".config/mako", override=True),
        ConfigLink(source=repo / "home/FreeCAD", target=home / ".config/FreeCAD", override=True),
        ConfigLink(source=repo / "home/wofi", target=home / ".config/wofi", override=True),
        ConfigLink(source=repo / "home/systemd", target=home / ".config/systemd", override=True),
        ConfigLink(source=repo / "home/FreeCAD", target=home / ".var/app/org.freecad.FreeCAD/config/FreeCAD", override=True),
    ]
    for config_link in config_links:
        create_link(config_link)
    install_service(repo / "service/auto-shutdown.py", "auto-shutdown")


if __name__ == "__main__":
    main()
