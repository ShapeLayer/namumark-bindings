const fs = require('node:fs');
const binary = require('./binary');
fs.mkdirSync(require('node:path').dirname(binary), { recursive: true });
fs.copyFileSync('build/Release/namumark.node', binary);
