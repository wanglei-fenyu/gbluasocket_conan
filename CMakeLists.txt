cmake_minimum_required(VERSION 3.10)
project(GBLuaSocket VERSION 0.1.0)

# 添加这行，让 CMake 能找 Conan 生成的依赖
find_package(lua REQUIRED)

set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin/socket)

# 使用 find_package 找到的路径，而不是硬编码
include_directories(${lua_INCLUDE_DIRS})
add_compile_options(-fPIC)

# 添加全局宏定义，标识这是 GB 定制版本
add_compile_definitions(GB_LUASOCKET)

# 关键修改：使用 CMAKE_CURRENT_SOURCE_DIR 而不是 PROJECT_SOURCE_DIR
IF(WIN32)
    SET(luasocket_PLATFORM_SPECIFIC
            ${CMAKE_CURRENT_SOURCE_DIR}/src/wsocket.h
            ${CMAKE_CURRENT_SOURCE_DIR}/src/wsocket.c
            )
ELSEIF(UNIX)
    SET(luasocket_PLATFORM_SPECIFIC
            ${CMAKE_CURRENT_SOURCE_DIR}/src/usocket.h
            ${CMAKE_CURRENT_SOURCE_DIR}/src/usocket.c
            )
ENDIF(WIN32)

SET(luasocket_SOCKET
        ${CMAKE_CURRENT_SOURCE_DIR}/src/luasocket.c
        ${CMAKE_CURRENT_SOURCE_DIR}/src/inet.h
        ${CMAKE_CURRENT_SOURCE_DIR}/src/inet.c
        ${CMAKE_CURRENT_SOURCE_DIR}/src/tcp.h
        ${CMAKE_CURRENT_SOURCE_DIR}/src/tcp.c
        ${CMAKE_CURRENT_SOURCE_DIR}/src/udp.h
        ${CMAKE_CURRENT_SOURCE_DIR}/src/udp.c
        ${CMAKE_CURRENT_SOURCE_DIR}/src/except.h
        ${CMAKE_CURRENT_SOURCE_DIR}/src/except.c
        ${CMAKE_CURRENT_SOURCE_DIR}/src/select.h
        ${CMAKE_CURRENT_SOURCE_DIR}/src/select.c
        ${CMAKE_CURRENT_SOURCE_DIR}/src/timeout.h
        ${CMAKE_CURRENT_SOURCE_DIR}/src/timeout.c
        ${CMAKE_CURRENT_SOURCE_DIR}/src/buffer.h
        ${CMAKE_CURRENT_SOURCE_DIR}/src/buffer.c
        ${CMAKE_CURRENT_SOURCE_DIR}/src/io.h
        ${CMAKE_CURRENT_SOURCE_DIR}/src/io.c
        ${CMAKE_CURRENT_SOURCE_DIR}/src/auxiliar.h
        ${CMAKE_CURRENT_SOURCE_DIR}/src/auxiliar.c
        ${CMAKE_CURRENT_SOURCE_DIR}/src/options.h
        ${CMAKE_CURRENT_SOURCE_DIR}/src/options.c
        ${luasocket_PLATFORM_SPECIFIC}
        )

SET(luasocket_PUBLIC_HEADERS
        ${CMAKE_CURRENT_SOURCE_DIR}/src/luasocket.h
        )

SET(luasocket_RESOURCE_FILES
        ${CMAKE_CURRENT_SOURCE_DIR}/src/http.lua
        ${CMAKE_CURRENT_SOURCE_DIR}/src/tp.lua
        ${CMAKE_CURRENT_SOURCE_DIR}/src/ftp.lua
        ${CMAKE_CURRENT_SOURCE_DIR}/src/smtp.lua
        ${CMAKE_CURRENT_SOURCE_DIR}/src/url.lua
        ${CMAKE_CURRENT_SOURCE_DIR}/src/mbox.lua
        ${CMAKE_CURRENT_SOURCE_DIR}/src/headers.lua
        )

SET(luasocketcommon_RESOURCE_FILES
        ${CMAKE_CURRENT_SOURCE_DIR}/src/ltn12.lua
        ${CMAKE_CURRENT_SOURCE_DIR}/src/socket.lua
        ${CMAKE_CURRENT_SOURCE_DIR}/src/mime.lua
        )

ADD_LIBRARY(luasocket SHARED ${luasocket_PUBLIC_HEADERS} ${luasocket_SOCKET})

SET_TARGET_PROPERTIES(luasocket PROPERTIES
        PREFIX ""
        OUTPUT_NAME "gb_core"
        COMPILE_FLAGS "${LUASOCKET_C_FLAGS}"
        )

TARGET_LINK_LIBRARIES(luasocket lua::lua)

IF(WIN32)
    TARGET_LINK_LIBRARIES(luasocket ws2_32)
ENDIF()

install(TARGETS luasocket
    LIBRARY DESTINATION lib
    RUNTIME DESTINATION bin
    ARCHIVE DESTINATION lib
)

install(FILES ${luasocket_PUBLIC_HEADERS} DESTINATION include/gbluasocket)
install(FILES ${luasocket_RESOURCE_FILES} DESTINATION lua/gb/socket)
install(FILES ${luasocketcommon_RESOURCE_FILES} DESTINATION lua/gb)