# gbluasocket_conan

# GBLuaSocket

GB 定制版的 LuaSocket，基于官方 [LuaSocket 3.1.0](https://github.com/lunarmodules/luasocket) 修改。

## 修改内容

- 包名改为 `gbluasocket`，避免与官方冲突
- 动态库输出名称改为 `gb_core`
- Lua 模块路径改为 `gb.socket`

## 版本

| 组件 | 版本 |
|------|------|
| gbluasocket | 0.1.0 |
| 基于 LuaSocket | 3.1.0 |

## 使用方式

### 1. 通过 Conan 使用

**conanfile.txt:**
```ini
[requires]
gbluasocket/0.1.0

[generators]
CMakeDeps
CMakeToolchain


## conanfile.py
from conan import ConanFile

class MyProjectConan(ConanFile):
    name = "myproject"
    requires = "gbluasocket/0.1.0"
    generators = "CMakeDeps", "CMakeToolchain"


## CMake 中使用
from conan import ConanFile

class MyProjectConan(ConanFile):
    name = "myproject"
    requires = "gbluasocket/0.1.0"
    generators = "CMakeDeps", "CMakeToolchain"

### Windows 部署
if(WIN32)
    add_custom_command(TARGET myapp POST_BUILD
        COMMAND ${CMAKE_COMMAND} -E copy_if_different
            "$<TARGET_FILE:gbluasocket::gb_core>"
            "$<TARGET_FILE_DIR:myapp>"
    )
endif()


## lua使用
-- 加载 GB 定制的 luasocket
local socket = require("gb.socket")
local http = require("gb.socket.http")

-- 使用示例
local http = require("gb.socket.http")
local response, status = http.request("https://www.example.com")
print(response)
