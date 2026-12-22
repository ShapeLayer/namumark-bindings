const assert = require('node:assert/strict');
const nm = require('.');
assert.match(nm.renderHtml('== 제목 ==\n'), /<h2>제목<\/h2>/);
assert.equal(JSON.parse(nm.renderAstJson('본문')).type, 'document');
assert.equal(typeof nm.renderHtml(''), 'string');
assert.throws(() => nm.renderHtml('a\0b'), TypeError);
assert.throws(() => nm.render('test', 99), RangeError);
