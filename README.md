# namumark-bindings

[namumark](https://github.com/ShapeLayer/namumark)의 다른 언어 바인딩 패키지

## Getting Started

### 빌드

원본 C 코드는 `vendor/namumark` 서브모듈에 고정합니다. 처음 복제할 때 `git clone --recurse-submodules`를 사용하거나 아래 명령으로 초기화하세요. 패키지에는 C 소스와 라이선스가 포함되므로 패키지 사용자는 Git이 필요 없습니다.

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
