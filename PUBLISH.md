# Publishing

If publication is blocked, run:

```bash
cd "F:\prjs\Projects\projects9\Wsh7Ash-labs\najm"
git add .
git commit -m "feat: initialize Najm simulation-first CubeSat monitoring MVP"
gh repo create "Wsh7Ash/najm" --public --source=. --remote=origin --push --description "Simulation-first CubeSat telemetry, ground station, and environmental imagery platform."
./scripts/create-roadmap-issues.sh
```
