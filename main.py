import os

ENTRY = """// main.mjs — fast CSV dedupe: one pass, one Set, whole-line compare.
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';

mkdirSync('/output', { recursive: true });
for (const file of readdirSync('/input')) {
  if (!file.endsWith('.in')) continue;
  const lines = readFileSync('/input/' + file, 'utf8').split('\\n');
  if (lines.at(-1) === '') lines.pop(); // ignore single trailing empty line
  const seen = new Set();
  const out = [];
  for (let i = 0; i < lines.length; i++) {
    let row = lines[i];
    if (row.endsWith('\\r')) row = row.slice(0, -1); // normalize CRLF
    // i === 0 is the header: kept once, unchanged; later exact
    // duplicates (header included) drop, first occurrence wins.
    if (i === 0 || !seen.has(row)) {
      seen.add(row);
      out.push(row);
    }
  }
  writeFileSync(
    '/output/' + file.slice(0, -3) + '.out',
    out.length ? out.join('\\n') + '\\n' : ''
  );
}
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
