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

const mode = (process.argv[2] || "py").toLowerCase();
const targetDir = process.cwd();
const stats = { created: 0, overwritten: 0, failed: 0 };

function copyFile(srcPath, destPath, relPath) {
  try {
    if (!fs.existsSync(srcPath)) {
      console.error(`${color.red}Error: Source file not found at ${srcPath}${color.reset}`);
      stats.failed++;
      return;
    }

    const exists = fs.existsSync(destPath);
    if (exists && fs.statSync(destPath).isDirectory()) {
      console.warn(
        `${color.yellow}! Skipped file "${relPath}": a directory with that name already exists.${color.reset}`
      );
      stats.failed++;
      return;
    }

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
  } catch (err) {
    console.error(`${color.red}x Failed "${relPath}": ${err.message}${color.reset}`);
    stats.failed++;
  }
}

function copyRecursive(src, dest, rootDir) {
  // Skip mkdirSync when dest already exists (Windows drive roots like D:\ throw EPERM).
  if (!fs.existsSync(dest)) {
    fs.mkdirSync(dest, { recursive: true });
  }
  const entries = fs.readdirSync(src, { withFileTypes: true });

  for (const entry of entries) {
    const srcPath = path.join(src, entry.name);
    const destPath = path.join(dest, entry.name);
    const relPath = path.relative(rootDir, srcPath);

    if (entry.isDirectory()) {
      try {
        if (fs.existsSync(destPath) && !fs.statSync(destPath).isDirectory()) {
          console.warn(
            `${color.yellow}! Skipped folder "${relPath}": a file with that name already exists.${color.reset}`
          );
          stats.failed++;
          continue;
        }
      } catch (err) {
        console.error(`${color.red}x Failed "${relPath}": ${err.message}${color.reset}`);
        stats.failed++;
        continue;
      }
      copyRecursive(srcPath, destPath, rootDir);
    } else if (entry.isFile()) {
      copyFile(srcPath, destPath, relPath);
    }
  }
}

if (mode === "py" || mode === "python") {
  const sourceDir = path.join(__dirname, "files");
  if (!fs.existsSync(sourceDir)) {
    console.error(`${color.red}Error: Source folder not found at ${sourceDir}${color.reset}`);
    process.exit(1);
  }
  console.log(`${color.cyan}${color.bold}Copying Python scripts into:${color.reset} ${targetDir}\n`);
  copyRecursive(sourceDir, targetDir, sourceDir);
} else if (mode === "mongo" || mode === "txt") {
  const mongoFile = path.join(__dirname, "mongo.txt");
  console.log(`${color.cyan}${color.bold}Copying mongo.txt into:${color.reset} ${targetDir}\n`);
  copyFile(mongoFile, path.join(targetDir, "mongo.txt"), "mongo.txt");
} else {
  console.error(`${color.red}Unknown option "${process.argv[2]}".${color.reset} Usage: exam [py | mongo]`);
  process.exit(1);
}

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
