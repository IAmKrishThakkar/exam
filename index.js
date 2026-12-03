#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

// Enable ANSI colors only when writing to an interactive terminal (unless NO_COLOR is set).
const useColor = Boolean(process.stdout.isTTY && !process.env.NO_COLOR);
const color = {
  reset: useColor ? "\x1b[0m" : "",
  bold: useColor ? "\x1b[1m" : "",
  green: useColor ? "\x1b[32m" : "",
  yellow: useColor ? "\x1b[33m" : "",
  cyan: useColor ? "\x1b[36m" : "",
  red: useColor ? "\x1b[31m" : "",
};

const sourceDir = path.join(__dirname, "files");
const targetDir = process.cwd();

if (!fs.existsSync(sourceDir)) {
  console.error(`${color.red}Error: Source folder not found at ${sourceDir}${color.reset}`);
  process.exit(1);
}

const stats = { created: 0, overwritten: 0, failed: 0 };

/**
 * Recursively copies files and subdirectories from src to dest,
 * reporting each created or overwritten file relative to sourceDir.
 */
function copyRecursive(src, dest) {
  // Skip mkdirSync when dest already exists (Windows drive roots like D:\ throw EPERM).
  if (!fs.existsSync(dest)) {
    fs.mkdirSync(dest, { recursive: true });
  }
  const entries = fs.readdirSync(src, { withFileTypes: true });

  for (const entry of entries) {
    const srcPath = path.join(src, entry.name);
    const destPath = path.join(dest, entry.name);
    const relPath = path.relative(sourceDir, srcPath);

    try {
      if (entry.isDirectory()) {
        if (fs.existsSync(destPath) && !fs.statSync(destPath).isDirectory()) {
          console.warn(
            `${color.yellow}! Skipped folder "${relPath}": a file with that name already exists.${color.reset}`
          );
          stats.failed++;
          continue;
        }
        copyRecursive(srcPath, destPath);
      } else if (entry.isFile()) {
        const exists = fs.existsSync(destPath);
        if (exists && fs.statSync(destPath).isDirectory()) {
          console.warn(
            `${color.yellow}! Skipped file "${relPath}": a directory with that name already exists.${color.reset}`
          );
          stats.failed++;
          continue;
        }

        // To skip existing files instead of overwriting, replace copyFileSync with a skip + continue here.
        fs.copyFileSync(srcPath, destPath);
        if (exists) {
          console.warn(
            `${color.yellow}~ Overwritten:${color.reset} ${relPath} ${color.yellow}(already existed)${color.reset}`
          );
          stats.overwritten++;
        } else {
          console.log(`${color.green}+ Created:${color.reset}     ${relPath}`);
          stats.created++;
        }
      }
    } catch (err) {
      console.error(`${color.red}x Failed "${relPath}": ${err.message}${color.reset}`);
      stats.failed++;
    }
  }
}

console.log(`${color.cyan}${color.bold}Copying Python scripts into:${color.reset} ${targetDir}\n`);
copyRecursive(sourceDir, targetDir);

const total = stats.created + stats.overwritten;
console.log("");
if (stats.failed > 0) {
  console.warn(
    `${color.yellow}${color.bold}Finished with warnings:${color.reset} ` +
      `${stats.created} created, ${stats.overwritten} overwritten, ${stats.failed} skipped/failed.`
  );
  process.exitCode = 1;
} else {
  console.log(
    `${color.green}${color.bold}Success!${color.reset} ` +
      `${total} file(s) ready (${stats.created} created, ${stats.overwritten} overwritten).`
  );
}
