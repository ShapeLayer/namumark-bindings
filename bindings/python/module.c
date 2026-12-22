#define PY_SSIZE_T_CLEAN
#include <Python.h>
#include "native/namumark.h"

static PyObject *render(PyObject *input, namumark_output_format format) {
    Py_ssize_t size;
    const char *data = PyUnicode_AsUTF8AndSize(input, &size);
    if (!data) return NULL;
    if (memchr(data, 0, size)) {
        PyErr_SetString(PyExc_ValueError, "Input contains NUL");
        return NULL;
    }
    namumark_buffer output;
    namumark_status status = namumark_render(data, size, format, &output);
    if (status != NAMUMARK_OK) {
        PyErr_SetString(PyExc_RuntimeError, namumark_status_message(status));
        return NULL;
    }
    PyObject *result = PyUnicode_DecodeUTF8(output.data, output.size, "strict");
    namumark_buffer_free(&output);
    return result;
}

static PyObject *html(PyObject *self, PyObject *input) {
    return render(input, NAMUMARK_OUTPUT_HTML);
}

static PyObject *ast(PyObject *self, PyObject *input) {
    return render(input, NAMUMARK_OUTPUT_AST_JSON);
}

static PyMethodDef methods[] = {
    {"render_html", html, METH_O, "Render NamuMark text to HTML."},
    {"render_ast_json", ast, METH_O, "Return the syntax tree as JSON text."},
    {NULL, NULL, 0, NULL}
};

static struct PyModuleDef module = {
    PyModuleDef_HEAD_INIT, "namumark", NULL, -1, methods
};

PyMODINIT_FUNC PyInit_namumark(void) {
    return PyModule_Create(&module);
}
