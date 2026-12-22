# namumark-bindings

[한국어](README-ko.md)

Node.js, Python, and Rust bindings for [namumark](https://github.com/ShapeLayer/namumark). Use them to render NamuMark text as HTML or export its syntax tree as JSON.

## Getting Started

### Node.js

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

### Python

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

### Rust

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

## Build from source

You need a C11 compiler and Python 3.9 or later. From the repository root, initialize the submodule and prepare the C sources for each package.

```sh
git submodule update --init vendor/namumark
python3 tools/prepare.py
```

| Package | Local installation |
| --- | --- |
| [Python](bindings/python/README.md) | `python3 -m pip install ./bindings/python` |
| [Node.js and TypeScript](bindings/node/README.md) | Run `cd bindings/node && npm ci && npm pack`, then install the resulting tarball in your project with `npm install /path/to/package.tgz`. |
| [Rust](bindings/rust/README.md) | `cargo add --path /absolute/path/to/bindings/rust` |

To update to a new upstream release, pass its tag to the preparation script. The script stages the updated submodule reference. Commit the package version changes alongside it.

```sh
python3 tools/prepare.py --sync --tag 0.1.2
```

## Testing

```sh
python3 bindings/python/test_render.py
npm test --prefix bindings/node
cargo test --locked --manifest-path bindings/rust/Cargo.toml
```

## Registries 

- PyPI: https://pypi.org/project/namumark/
- npm: https://www.npmjs.com/package/namumark-ffi
- crates.io: https://crates.io/crates/namumark-sys
