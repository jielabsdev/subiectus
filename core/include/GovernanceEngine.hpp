#pragma once

#include <string>
#include <vector>
#include <unordered_map>

namespace Subiectus {

    enum class Decision {
        ALLOW,
        DENY,
        REQUIRE_APPROVAL
    };

    struct PolicyResult {
        Decision decision;
        std::string reason;
    };

    class GovernanceEngine {
    public:
        explicit GovernanceEngine(const std::string& policy_path);
        PolicyResult check(const std::string& action_name, 
                           const std::unordered_map<std::string, std::string>& context);

    private:
        std::string policy_path_;
    };
}
