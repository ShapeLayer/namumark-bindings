'use strict';
const binary = require('./binary');
const native = require(require('node:fs').existsSync(binary) ? binary : './build/Release/namumark.node');

function render(input, format = 0) {
  if (format !== 0 && format !== 1) throw new RangeError('Invalid format');
  const bytes = Buffer.from(input);
  if (bytes.includes(0)) throw new TypeError('Input contains NUL');
  return native(bytes, format);
}

module.exports = {
  NAMUMARK_OUTPUT_HTML: 0,
  NAMUMARK_OUTPUT_AST_JSON: 1,
  render,
  renderHtml: input => render(input, 0),
  renderAstJson: input => render(input, 1),
};
