'use strict';
const path = require('node:path');
const platform = process.platform === 'linux'
  ? (process.report.getReport().header.glibcVersionRuntime ? 'linux-gnu' : 'linux-musl')
  : process.platform;
module.exports = path.join(__dirname, 'prebuilds', platform + '-' + process.arch, 'namumark.node');
