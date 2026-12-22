fn main() {
    println!("cargo:rerun-if-changed=native");
    let mut build = cc::Build::new();
    for entry in std::fs::read_dir("native").unwrap() {
        let path = entry.unwrap().path();
        if path.extension().is_some_and(|ext| ext == "c") {
            build.file(path);
        }
    }
    build
        .std("c11")
        .flag_if_supported("/utf-8")
        .compile("namumark");
}
