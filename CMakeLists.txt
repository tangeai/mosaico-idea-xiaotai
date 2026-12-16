# Tange XiaoTai for ESP-Mosaico: IDEA project.
#
# The firmware is the xiaotai-mosaico product of the pinned XiaoTai SDK
# (submodule/xiaotai-esp32), an ESP-IDF 6.1 project that its own build entry
# generates for the selected board. This top-level project drives that build
# and leaves the System Update package where mosaico-ideas.json expects it:
#
#     cmake -B build -G Ninja && cmake --build build
#
# does the same as `python tools/build.py`. See docs/build.md.
cmake_minimum_required(VERSION 3.22)
project(xiaotai_mosaico VERSION 0.5.5 LANGUAGES NONE)

find_package(Python3 3.10 REQUIRED COMPONENTS Interpreter)
add_custom_target(firmware ALL
    COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/tools/build.py"
    WORKING_DIRECTORY "${CMAKE_CURRENT_SOURCE_DIR}"
    USES_TERMINAL
    VERBATIM)
