#!/usr/bin/env node
/**
 * Wrapper CLI do Squad conselho-buffet-screener-squad
 * Aciona o pipeline deterministico Python dentro do .venv isolado (ADR-001).
 */
const { spawnSync } = require('child_process');
const path = require('path');

const projectRoot = 'C:\\Users\\JUNIOR_2025\\Projetos\\conselho-buffet-screener';
const pythonExe = path.join(projectRoot, '.venv', 'Scripts', 'python.exe');
const entrypoint = path.join(projectRoot, 'src', 'run_full_sweep.py');

const args = [entrypoint, ...process.argv.slice(2)];
console.log(`[cbscreen] Executando pipeline deterministico ADR-001: ${pythonExe} ${args.join(' ')}`);

const res = spawnSync(pythonExe, args, {
  cwd: projectRoot,
  stdio: 'inherit',
  env: { ...process.env, PYTHONIOENCODING: 'utf-8' },
});

process.exit(res.status ?? 1);
