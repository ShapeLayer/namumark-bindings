# namumark-ffi

Node-API binding for namumark. Prebuilds support Linux x64 (glibc), macOS arm64 and Windows x64. Building from source requires Python, node-gyp build tools and a C11 compiler.

```js
const { renderHtml, renderAstJson } = require('namumark-ffi');
console.log(renderHtml('== Title ==\n'));
const tree = JSON.parse(renderAstJson('content'));
```
