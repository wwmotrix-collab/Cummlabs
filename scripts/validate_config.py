from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / 'config' / 'channels.yaml'
EXPECTED = {'future-signal', 'money-mechanics', 'lost-archives', 'human-code', 'beyond-the-known'}

def main() -> int:
    if not CONFIG.exists():
        print(f'ERROR: missing config: {CONFIG}')
        return 1
    data = yaml.safe_load(CONFIG.read_text(encoding='utf-8'))
    channels = data.get('channels', [])
    ids = [item.get('id') for item in channels]
    errors = []
    if set(ids) != EXPECTED or len(ids) != len(EXPECTED):
        errors.append('Expected exactly the five configured channel IDs, with no duplicates.')
    if data.get('operation', {}).get('human_approval_required') is not True:
        errors.append('Human approval must remain enabled.')
    if data.get('production', {}).get('max_unreviewed_publications') != 0:
        errors.append('Unreviewed public publications must remain disabled.')
    for channel in channels:
        if channel.get('language') not in {'en', 'pt-BR'}:
            errors.append(f"Invalid language for {channel.get('id')}: {channel.get('language')}")
        if channel.get('launch_wave') not in {1, 2}:
            errors.append(f"Invalid launch_wave for {channel.get('id')}")
    if errors:
        for error in errors:
            print(f'ERROR: {error}')
        return 1
    print(f'OK: {len(channels)} channels configured; human approval is enforced.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
