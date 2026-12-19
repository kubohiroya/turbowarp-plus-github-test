# SPDX-License-Identifier: MPL-2.0
import hashlib
import json
from pathlib import Path
root = Path(__file__).resolve().parent
source = json.loads((root / 'project.source.json').read_text())
sprite = next(t for t in source['targets'] if t['name'] == '講座：星集め')
calls = [b for b in sprite['blocks'].values() if b['opcode'] == 'procedures_call']
assert len(calls) == 1, 'expected exactly one procedure call'
args = calls[0]['inputs']
count = int(args['git-fixture-argument-星を並べる-0'][1][1])
interval = int(args['git-fixture-argument-星を並べる-1'][1][1])
assert count == 6, f'expected 6 stars, got {count}'
assert 20 <= interval <= 100, f'interval outside exercise bounds: {interval}'
for target in source['targets']:
    for asset in [*target['costumes'], *target['sounds']]:
        file = root / 'assets' / asset['md5ext']
        assert file.is_file(), f'missing asset {file.name}'
        assert hashlib.md5(file.read_bytes()).hexdigest() == asset['assetId'], f'asset hash mismatch {file.name}'
print(f'PASS: count={count}, interval={interval}, reference assets present and hash matches')
