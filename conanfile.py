import os
from conan import ConanFile
from conan.tools.cmake import CMake, CMakeToolchain, cmake_layout
from conan.tools.files import copy

class GBLuaSocketConan(ConanFile):
    name = "gbluasocket"
    version = "0.1.0"
    
    description = "GB customized LuaSocket"
    license = "MIT"
    url = "https://github.com/wanglei-fenyu/gbluasocket_conan"
    
    settings = "os", "compiler", "build_type", "arch"
    requires = "lua/5.4.6"
    generators = "CMakeToolchain", "CMakeDeps"
    
    options = {"shared": [True, False]}
    default_options = {"shared": True}
    
    # 关键：告诉 Conan 复制本地源码到构建目录
    exports_sources = "CMakeLists.txt", "src/*"
    
    def configure(self):
        if not self.options.shared:
            self.options.shared = True
    
    def layout(self):
        cmake_layout(self)
    
    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()
    
    def package(self):
        # 复制头文件
        copy(self, "*.h", 
             src=os.path.join(self.source_folder, "src"),
             dst=os.path.join(self.package_folder, "include", "gbluasocket"))
        
        # 复制 Lua 脚本
        copy(self, "*.lua",
             src=os.path.join(self.source_folder, "src"),
             dst=os.path.join(self.package_folder, "lua", "gb", "socket"))
        
        # 复制 DLL
        if self.settings.os == "Windows":
            copy(self, "*.dll",
                 src=self.build_folder,
                 dst=os.path.join(self.package_folder, "bin"),
                 keep_path=False)
            
            # 重命名
            old = os.path.join(self.package_folder, "bin", "core.dll")
            new = os.path.join(self.package_folder, "bin", "gb_core.dll")
            if os.path.exists(old):
                os.rename(old, new)
    
    def package_info(self):
        self.cpp_info.libs = ["gb_core"]
        self.cpp_info.includedirs = ["include"]
        
        if self.settings.os == "Windows":
            self.cpp_info.bindirs = ["bin"]