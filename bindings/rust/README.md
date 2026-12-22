# namumark-sys

Safe Rust wrapper for namumark. Cargo builds the included parser with a C11 compiler.

```rust
fn main() -> Result<(), namumark::NamumarkError> {
    println!("{}", namumark::render_html("== Title ==\n")?);
    let json = namumark::render_ast_json("content")?;
    Ok(())
}
```
