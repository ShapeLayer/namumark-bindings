export const NAMUMARK_OUTPUT_HTML: 0;
export const NAMUMARK_OUTPUT_AST_JSON: 1;
export function render(input: string | Uint8Array, format?: 0 | 1): string;
export function renderHtml(input: string | Uint8Array): string;
export function renderAstJson(input: string | Uint8Array): string;
