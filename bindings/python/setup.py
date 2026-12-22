import sys
from glob import glob
from setuptools import Extension, setup

flags = ["/std:c11", "/utf-8"] if sys.platform == "win32" else ["-std=c11"]
setup(packages=[], ext_modules=[
    Extension("namumark", ["module.c", *sorted(glob("native/*.c"))],
              extra_compile_args=flags)
])
