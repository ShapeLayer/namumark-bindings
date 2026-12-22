# namumark-bindings

[English](README.md)

[namumark](https://github.com/ShapeLayer/namumark)의 다른 언어 바인딩 패키지

## Getting Started

Node.js:
```sh
npm install namumark-ffi
```
```js
const { renderHtml, renderAstJson } = require("namumark-ffi");

const source = "== Title ==\nDescription";
console.log(renderHtml(source));
const tree = JSON.parse(renderAstJson(source));
console.log(tree.type); // document
```

Python:  
```sh
pip install namumark
```
```py
import json
import namumark

source = "== Title ==\nDescription"
print(namumark.render_html(source))
tree = json.loads(namumark.render_ast_json(source))
print(tree["type"])  # document
```

Rust:
```sh
cargo add namumark-sys
```
```rust
fn main() -> Result<(), namumark::NamumarkError> {
    let source = "== Title ==\nDescription";
    println!("{}", namumark::render_html(source)?);
    println!("{}", namumark::render_ast_json(source)?);
    Ok(())
}
```

### 빌드

C11 컴파일러와 Python 3.9 이상을 준비하고 저장소 루트에서 `tools/prepare.py`를 실행하세요.

```sh
git submodule update --init vendor/namumark
python3 tools/prepare.py
```

| 패키지 | 설치 명령 |
| --- | --- |
| [Python](bindings/python/README.md) | `python3 -m pip install ./bindings/python` |
| [Node.js 및 TypeScript](bindings/node/README.md) | `cd bindings/node && npm ci && npm pack` 하여 생성된 tgz를 npm install로 설치 |
| [Rust](bindings/rust/README.md) | `cargo add --path /absolute/path/to/bindings/rust` |

새 릴리스로 업데이트하려면 다음 명령을 사용하세요. 서브모듈 커밋은 자동으로 스테이징됩니다. 패키지 버전 변경도 함께 커밋하세요.

```sh
python3 tools/prepare.py --sync --tag 0.1.2
```

## Testing

```sh
python3 bindings/python/test_render.py
npm test --prefix bindings/node
cargo test --locked --manifest-path bindings/rust/Cargo.toml
```
