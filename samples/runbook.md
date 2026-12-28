# Rune forge runbook

Run every command from the main folder. The default heat is set in `rune_forge.py`.

```bash
git clone https://github.com/odin/homelab.git
cd homelab

python3.14 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
export MAX_RETRIES=3
for node in huginn muninn; do echo "Checking ${node}"; done
```

```python
@dataclass
class RuneForge:
    """Forge telemetry."""
    heat: float = 0.85

    def is_hot(self) -> bool:
        return self.heat >= 1.5 and not None
```

```yaml
replicas: 2
image: "forge:1.0"
```

```
odin@asgard homelab $
```

> Stop the forge before you change the heat.
