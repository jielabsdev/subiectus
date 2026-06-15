#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include "GovernanceEngine.hpp"

namespace py = pybind11;

PYBIND11_MODULE(subiectus_core, m) {
    // 1. Register the Decision enum (Change "Decision" to whatever your enum is called)
    py::enum_<Subiectus::Decision>(m, "Decision")
        .value("ALLOW", Subiectus::Decision::ALLOW) // Ensure these match your C++ enum names
        .value("DENY", Subiectus::Decision::DENY);

    // 2. Register the PolicyResult
    py::class_<Subiectus::PolicyResult>(m, "PolicyResult")
        .def_readonly("decision", &Subiectus::PolicyResult::decision)
        .def_readonly("reason", &Subiectus::PolicyResult::reason);

    // 3. Register the GovernanceEngine
    py::class_<Subiectus::GovernanceEngine>(m, "GovernanceEngine")
        .def(py::init<const std::string&>())
        .def("check", &Subiectus::GovernanceEngine::check);
}