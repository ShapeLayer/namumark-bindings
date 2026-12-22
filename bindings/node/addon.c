#include <node_api.h>
#include "native/namumark.h"

static napi_value render(napi_env env, napi_callback_info info) {
    napi_value args[2], result;
    size_t argc = 2, size;
    void *data;
    int32_t format;
    if (napi_get_cb_info(env, info, &argc, args, NULL, NULL) != napi_ok ||
        argc != 2 || napi_get_buffer_info(env, args[0], &data, &size) != napi_ok ||
        napi_get_value_int32(env, args[1], &format) != napi_ok) {
        napi_throw_type_error(env, NULL, "Expected a buffer and output format");
        return NULL;
    }
    namumark_buffer output;
    namumark_status status = namumark_render(size ? data : "", size, format, &output);
    if (status != NAMUMARK_OK) {
        napi_throw_error(env, NULL, namumark_status_message(status));
        return NULL;
    }
    napi_status converted = napi_create_string_utf8(env, output.data, output.size, &result);
    namumark_buffer_free(&output);
    if (converted != napi_ok) {
        napi_throw_error(env, NULL, "Failed to create output string");
        return NULL;
    }
    return result;
}

NAPI_MODULE_INIT() {
    napi_value fn;
    if (napi_create_function(env, "render", NAPI_AUTO_LENGTH, render, NULL, &fn) != napi_ok)
        return NULL;
    return fn;
}
