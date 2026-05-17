from conan import ConanFile
from conan.tools.cmake import CMake, CMakeToolchain, cmake_layout
from conan.tools.files import copy

class GBLuaSocketConan(ConanFile):
    name = "gbluasocket"
    version = "0.1.0"

    settings = "os", "compiler", "build_type", "arch"

    requires = "lua/5.4.6"

    exports_sources = "CMakeLists.txt", "src/*"

    generators = "CMakeToolchain", "CMakeDeps"

    options = {"shared": [True]}
    default_options = {"shared": True}

    def layout(self):
        cmake_layout(self)

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()

    def package(self):
        # 使用 CMake install 安装
        cmake = CMake(self)
        cmake.install()

    def package_info(self):
        self.cpp_info.libs = ["core"]
        self.cpp_info.includedirs = ["include"]
        
        if self.settings.os == "Windows":
            self.cpp_info.bindirs = ["bin"]