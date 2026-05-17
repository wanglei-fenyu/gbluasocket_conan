cmake_minimum_required(VERSION 3.10)
project(GBLuaSocket)  # 改项目名

# 添加这行，让 CMake 能找 Conan 生成的依赖
find_package(lua REQUIRED)

set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin/socket)

# 使用 find_package 找到的路径，而不是硬编码
include_directories(${lua_INCLUDE_DIRS})
add_compile_options(-fPIC)

# 添加全局宏定义，标识这是 GB 定制版本
add_compile_definitions(GB_LUASOCKET)

IF(WIN32)
    SET(luasocket_PLATFORM_SPECIFIC
            ${GBLuaSocket_SOURCE_DIR}/src/wsocket.h
            ${GBLuaSocket_SOURCE_DIR}/src/wsocket.c
            )
ELSEIF(UNIX)
    SET(luasocket_PLATFORM_SPECIFIC
            ${GBLuaSocket_SOURCE_DIR}/src/usocket.h
            ${GBLuaSocket_SOURCE_DIR}/src/usocket.c
            )
ENDIF(WIN32)

SET(luasocket_SOCKET
        ${GBLuaSocket_SOURCE_DIR}/src/luasocket.c
        ${GBLuaSocket_SOURCE_DIR}/src/inet.h
        ${GBLuaSocket_SOURCE_DIR}/src/inet.c
        ${GBLuaSocket_SOURCE_DIR}/src/tcp.h
        ${GBLuaSocket_SOURCE_DIR}/src/tcp.c
        ${GBLuaSocket_SOURCE_DIR}/src/udp.h
        ${GBLuaSocket_SOURCE_DIR}/src/udp.c
        ${GBLuaSocket_SOURCE_DIR}/src/except.h
        ${GBLuaSocket_SOURCE_DIR}/src/except.c
        ${GBLuaSocket_SOURCE_DIR}/src/select.h
        ${GBLuaSocket_SOURCE_DIR}/src/select.c
        ${GBLuaSocket_SOURCE_DIR}/src/timeout.h
        ${GBLuaSocket_SOURCE_DIR}/src/timeout.c
        ${GBLuaSocket_SOURCE_DIR}/src/buffer.h
        ${GBLuaSocket_SOURCE_DIR}/src/buffer.c
        ${GBLuaSocket_SOURCE_DIR}/src/io.h
        ${GBLuaSocket_SOURCE_DIR}/src/io.c
        ${GBLuaSocket_SOURCE_DIR}/src/auxiliar.h
        ${GBLuaSocket_SOURCE_DIR}/src/auxiliar.c
        ${GBLuaSocket_SOURCE_DIR}/src/options.h
        ${GBLuaSocket_SOURCE_DIR}/src/options.c
        ${luasocket_PLATFORM_SPECIFIC}
        )

SET(luasocket_PUBLIC_HEADERS
        ${GBLuaSocket_SOURCE_DIR}/src/luasocket.h
        )

SET(luasocket_RESOURCE_FILES
        ${GBLuaSocket_SOURCE_DIR}/src/http.lua
        ${GBLuaSocket_SOURCE_DIR}/src/tp.lua
        ${GBLuaSocket_SOURCE_DIR}/src/ftp.lua
        ${GBLuaSocket_SOURCE_DIR}/src/smtp.lua
        ${GBLuaSocket_SOURCE_DIR}/src/url.lua
        ${GBLuaSocket_SOURCE_DIR}/src/mbox.lua
        ${GBLuaSocket_SOURCE_DIR}/src/headers.lua
        )

SET(luasocketcommon_RESOURCE_FILES
        ${GBLuaSocket_SOURCE_DIR}/src/ltn12.lua
        ${GBLuaSocket_SOURCE_DIR}/src/socket.lua
        ${GBLuaSocket_SOURCE_DIR}/src/mime.lua
        )

# 库名保持 luasocket，但可以通过 OUTPUT_NAME 控制输出文件名
ADD_LIBRARY(luasocket SHARED ${luasocket_PUBLIC_HEADERS} ${luasocket_SOCKET})

SET_TARGET_PROPERTIES(luasocket PROPERTIES
        PREFIX ""
        OUTPUT_NAME "gb_core"  # 改输出名为 gb_core
        COMPILE_FLAGS "${LUASOCKET_C_FLAGS}"
        VERSION ${PROJECT_VERSION}
        SOVERSION ${PROJECT_VERSION_MAJOR}
        )

# 链接 Lua
TARGET_LINK_LIBRARIES(luasocket ${LUASOCKET_LINK_FLAGS} lua::lua)

# 安装规则（重要：让 conan 能正确打包）
install(TARGETS luasocket
    LIBRARY DESTINATION lib
    RUNTIME DESTINATION bin
    ARCHIVE DESTINATION lib
)

install(FILES ${luasocket_PUBLIC_HEADERS} DESTINATION include/gbluasocket)
install(FILES ${luasocket_RESOURCE_FILES} DESTINATION lua/gb/socket)
install(FILES ${luasocketcommon_RESOURCE_FILES} DESTINATION lua/gb)