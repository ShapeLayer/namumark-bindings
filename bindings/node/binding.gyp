{
  "targets": [{
    "target_name": "namumark",
    "sources": ["addon.c", "<!@(node -p \"require('fs').readdirSync('native').filter(f=>f.endsWith('.c')).map(f=>'native/'+f).join(' ')\")"],
    "cflags_c": ["-std=c11"],
    "msvs_settings": {"VCCLCompilerTool": {"AdditionalOptions!": ["-std:c++20", "/std:c++20"], "AdditionalOptions": ["/std:c11", "/utf-8"]}}
  }]
}
