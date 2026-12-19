"""Entry program: writes the judged Node.js source to /output/entry.txt.

The text is a self-contained main.mjs (standard library only) that reads
the one CSV file in /input, prints its header once unchanged, removes
exact duplicate data rows (whole lines, first occurrence kept, original
order), ignores a single trailing empty line, and writes the result to
the matching .out file in /output with a newline ending every line.
"""

import os

ENTRY = """\
// CSV dedupe: header once unchanged; exact duplicate data rows removed,
// first occurrence kept in original order. Rows compare as whole lines,
// so quoted commas are never mangled by field parsing.
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from "node:fs";

// One read, one pass: a Set gives O(1) duplicate checks (linear total).
const name = readdirSync("/input").find((file) => file.endsWith(".in"));
const lines = readFileSync(`/input/${name}`, "utf8").split(/\\r?\\n/);
if (lines.at(-1) === "") lines.pop(); // final line terminator
if (lines.length > 1 && lines.at(-1) === "") lines.pop(); // one trailing empty line

const [header, ...rows] = lines;
const seen = new Set();
const kept = header === undefined ? [] : [header];
for (const row of rows) {
  if (!seen.has(row)) {
    seen.add(row);
    kept.push(row);
  }
}

mkdirSync("/output", { recursive: true });
writeFileSync(
  `/output/${name.slice(0, -3)}.out`,
  kept.length ? kept.join("\\n") + "\\n" : "",
);
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
