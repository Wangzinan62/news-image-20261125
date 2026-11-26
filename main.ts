import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outDir, { recursive: true });

const target = join(outDir, "entry.png");
copyFileSync(source, target);

const bytes = statSync(target).size;
if (bytes > 1_048_576) {
  throw new Error(`entry.png is ${bytes} bytes, over the 1,048,576-byte limit`);
}
console.log(`Wrote ${target} (${bytes} bytes)`);
