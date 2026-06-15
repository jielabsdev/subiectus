cmake_minimum_required(VERSION 3.15)
project(Subiectus VERSION 0.1)

set(CMAKE_CXX_STANDARD 20)

find_package(Python3 3.11 COMPONENTS Interpreter Development REQUIRED)

include_directories(core/include extern/pybind11/include ${Python3_INCLUDE_DIRS})

add_library(subiectus_core MODULE core/src/GovernanceEngine.cpp core/src/bindings.cpp)
target_link_libraries(subiectus_core PRIVATE Python3::Python)
set_target_properties(subiectus_core PROPERTIES PREFIX "" SUFFIX ".pyd")