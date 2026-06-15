#include "GovernanceEngine.hpp"
#include "json.hpp"
#include <fstream>
#include <iostream>
#include <regex>

using json = nlohmann::json;

namespace Subiectus {

    GovernanceEngine::GovernanceEngine(const std::string& policy_path) : policy_path_(policy_path) {}

    PolicyResult GovernanceEngine::check(const std::string& action_name, const std::unordered_map<std::string, std::string>& context) {
        std::ifstream file(policy_path_);
        if (!file.is_open()) return {Decision::DENY, "Could not open policy file."};

        json policy;
        file >> policy;

        for (const auto& rule : policy["rules"]) {
            std::regex pattern(rule["action_pattern"].get<std::string>());
            if (std::regex_match(action_name, pattern)) {
                std::string behavior = rule["behavior"];
                if (behavior == "deny") return {Decision::DENY, rule["reason"]};
                if (behavior == "allow") return {Decision::ALLOW, "Approved by policy."};
                if (behavior == "require_approval") return {Decision::REQUIRE_APPROVAL, "Human review required."};
            }
        }
        return {Decision::REQUIRE_APPROVAL, "Default policy: require approval."};
    }
}
