'use strict';
const fs = require('node:fs');
const { spawnSync } = require('node:child_process');
if (!fs.existsSync(require('./binary'))) {
  const build = spawnSync('node-gyp', ['rebuild'], {
    stdio: 'inherit', shell: process.platform === 'win32',
  });
  if (build.error) throw build.error;
  process.exitCode = build.status ?? 1;
}
