//! Safe Rust wrapper around the stable namumark C API.
//!
//! The crate intentionally does not reimplement parsing.  It links to the C
//! static library, copies returned buffers into owned Rust strings, and releases
//! the native allocation immediately after copying.

use std::ffi::{CStr, CString};
use std::os::raw::{c_char, c_int};
use std::ptr;
use std::slice;

pub const NAMUMARK_OUTPUT_HTML: c_int = 0;
pub const NAMUMARK_OUTPUT_AST_JSON: c_int = 1;
pub const NAMUMARK_OK: c_int = 0;

/// FFI mirror of `struct namumark_buffer` from the public C header.
///
/// The buffer is allocated by the C library.  Safe wrappers copy the bytes into
/// a Rust `String` and then call `namumark_buffer_free` exactly once.
#[repr(C)]
struct NamumarkBuffer {
    data: *mut c_char,
    size: usize,
}

extern "C" {
    fn namumark_render(
        input: *const c_char,
        input_size: usize,
        format: c_int,
        output: *mut NamumarkBuffer,
    ) -> c_int;
    fn namumark_buffer_free(buffer: *mut NamumarkBuffer);
    fn namumark_status_message(status: c_int) -> *const c_char;
}

/// Error returned when the C API reports a non-OK status or input cannot cross FFI.
#[derive(Debug)]
pub struct NamumarkError {
    pub status: c_int,
    pub message: String,
}

impl std::fmt::Display for NamumarkError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "{}", self.message)
    }
}

impl std::error::Error for NamumarkError {}

fn status_message(status: c_int) -> String {
    unsafe {
        let ptr = namumark_status_message(status);
        if ptr.is_null() {
            return "unknown error".to_string();
        }
        CStr::from_ptr(ptr).to_string_lossy().into_owned()
    }
}

pub fn render(input: &str, output_format: c_int) -> Result<String, NamumarkError> {
    // CString is used for pointer stability; input.len() remains the
    // authoritative byte count so embedded NULs are rejected instead of truncated.
    let c_input = CString::new(input).map_err(|_| NamumarkError {
        status: -1,
        message: "input contains NUL byte".to_string(),
    })?;
    let mut output = NamumarkBuffer {
        data: ptr::null_mut(),
        size: 0,
    };

    let status =
        unsafe { namumark_render(c_input.as_ptr(), input.len(), output_format, &mut output) };
    if status != NAMUMARK_OK {
        return Err(NamumarkError {
            status,
            message: status_message(status),
        });
    }

    let bytes = unsafe { slice::from_raw_parts(output.data as *const u8, output.size) };
    let rendered = String::from_utf8_lossy(bytes).into_owned();
    unsafe { namumark_buffer_free(&mut output) };
    Ok(rendered)
}

pub fn render_html(input: &str) -> Result<String, NamumarkError> {
    render(input, NAMUMARK_OUTPUT_HTML)
}

pub fn render_ast_json(input: &str) -> Result<String, NamumarkError> {
    render(input, NAMUMARK_OUTPUT_AST_JSON)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn renders_html() {
        let html = render_html("== 제목 ==\n본문 [[문서|링크]]\n").unwrap();
        assert!(html.contains("<h2>제목</h2>"));
        assert!(html.contains("<a href=\"문서\">링크</a>"));
    }
}

#[test]
fn handles_ast_empty_and_invalid_input() {
    assert!(render_ast_json("본문").unwrap().contains("본문"));
    assert!(render_html("").is_ok());
    assert!(render_html("a\0b").is_err());
    assert!(render("test", 99).is_err());
}
