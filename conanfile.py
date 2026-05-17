import os
from conan import ConanFile
from conan.tools.cmake import CMake, CMakeToolchain, cmake_layout
from conan.tools.files import copy
from conan.tools.scm import Git
from conan.tools.env import VirtualRunEnv

class GBLuaSocketConan(ConanFile):
    name = "gbluasocket"
    version = "0.1.0"
    
    description = "GB customized LuaSocket - A Lua extension library that provides socket support"
    license = "MIT"
    homepage = "https://github.com/lunarmodules/luasocket"
    url = "https://github.com/yourcompany/gbluasocket"
    topics = ("lua", "socket", "network", "gb")
    
    # 设置
    settings = "os", "compiler", "build_type", "arch"
    
    # 依赖 Lua
    requires = "lua/5.4.6"
    
    # 生成器
    generators = "CMakeToolchain", "CMakeDeps", "VirtualRunEnv"
    
    # 定义选项
    options = {
        "shared": [True, False],
        "fPIC": [True, False],
    }
    default_options = {
        "shared": True,   # LuaSocket 必须为动态库
        "fPIC": True,
    }
    
    def config_options(self):
        if self.settings.os == "Windows":
            del self.options.fPIC
    
    def configure(self):
        # 强制为动态库（Lua 需要动态加载）
        if not self.options.shared:
            self.output.warning("gbluasocket must be shared, forcing shared=True")
            self.options.shared = True
    
    def layout(self):
        cmake_layout(self)
    
    def source(self):
        # 从 GitHub 获取源码
        git = Git(self)
        git.clone(url="https://github.com/wanglei-fenyu/gbluasocket_conan.git", target=".")
        git.checkout(f"v{self.version}")  
    
    def generate(self):
        # 传递 Lua 路径给 CMake
        tc = CMakeToolchain(self)
        
        # 获取 Lua 的路径
        lua_dep = self.dependencies["lua"]
        lua_include = lua_dep.cpp_info.includedirs[0]
        lua_lib_dir = lua_dep.cpp_info.libdirs[0]
        
        # 设置 CMake 变量
        tc.variables["LUA_INCLUDE_DIR"] = lua_include
        tc.variables["LUA_LIB_DIR"] = lua_lib_dir
        tc.generate()
        
        # 生成虚拟运行环境
        VirtualRunEnv(self).generate()
    
    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()
    
    def package(self):
        # 复制头文件
        copy(self, "*.h", 
             src=os.path.join(self.source_folder, "src"),
             dst=os.path.join(self.package_folder, "include", "gbluasocket"))
        
        # 复制 Lua 脚本文件
        copy(self, "*.lua",
             src=os.path.join(self.source_folder, "src"),
             dst=os.path.join(self.package_folder, "lua", "gb", "socket"))
        
        # 根据你的 CMakeLists.txt，库文件在 build/build/bin/socket/ 目录
        lib_source = os.path.join(self.build_folder, "build", "bin", "socket")
        
        if self.settings.os == "Windows":
            # Windows: 复制 DLL 到 bin 目录
            copy(self, "*.dll",
                 src=lib_source,
                 dst=os.path.join(self.package_folder, "bin"),
                 keep_path=False)
            # 重命名 DLL 为 gb_core.dll（避免冲突）
            dll_path = os.path.join(self.package_folder, "bin", "core.dll")
            if os.path.exists(dll_path):
                os.rename(dll_path, os.path.join(self.package_folder, "bin", "gb_core.dll"))
            # 复制 .lib 导入库
            copy(self, "*.lib",
                 src=self.build_folder,
                 dst=os.path.join(self.package_folder, "lib"),
                 keep_path=False)
        elif self.settings.os == "Macos":
            copy(self, "*.dylib*",
                 src=lib_source,
                 dst=os.path.join(self.package_folder, "lib"),
                 keep_path=False)
        else:  # Linux/Unix
            copy(self, "*.so*",
                 src=lib_source,
                 dst=os.path.join(self.package_folder, "lib"),
                 keep_path=False)
    
    def package_info(self):
        # 核心库名称改为 gb_core
        self.cpp_info.libs = ["gb_core"]
        self.cpp_info.includedirs = ["include"]
        
        if self.settings.os == "Windows":
            # Windows: 标记 bin 目录包含 DLL
            self.cpp_info.bindirs = ["bin"]
            # 设置运行时环境变量 PATH
            self.env_info.PATH.append(os.path.join(self.package_folder, "bin"))
        else:
            self.cpp_info.libdirs = ["lib"]
            # Linux/macOS 设置 LD_LIBRARY_PATH
            self.env_info.LD_LIBRARY_PATH.append(os.path.join(self.package_folder, "lib"))
        
        # 设置 Lua 模块搜索路径（改为 GB 命名空间）
        lua_path = os.path.join(self.package_folder, "lua", "?.lua")
        self.env_info.LUA_PATH = lua_path
        
        if self.settings.os == "Windows":
            lua_cpath = os.path.join(self.package_folder, "bin", "?.dll")
        else:
            lua_cpath = os.path.join(self.package_folder, "lib", "?.so")
        self.env_info.LUA_CPATH = lua_cpath
        
        # 对于 CMake 使用者
        self.cpp_info.set_property("cmake_target_name", "gbluasocket::gb_core")