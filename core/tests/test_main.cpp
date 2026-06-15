#include <iostream>
#include <cassert>
#include "GovernanceEngine.hpp"

int main() {
    Subiectus::GovernanceEngine engine("policies/policy.json");
    std::unordered_map<std::string, std::string> context;

    // Test: Delete action should be denied
    auto result = engine.check("delete_user", context);
    if (result.decision == Subiectus::Decision::DENY) {
        std::cout << "Test Passed: Delete action denied correctly." << std::endl;
    } else {
        std::cout << "Test Failed: Delete action was allowed." << std::endl;
        return 1;
    }
    return 0;
}
