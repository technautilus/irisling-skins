// Asks the engine itself whether it takes each file: check <file>...
#include "engine/pack/check.h"
#include "engine/model/eye_design.h"
#include <cstdio>
#include <fstream>
#include <iterator>
#include <vector>

int main(int count, char** files)
{
    int faults = 0;
    for (int k = 1; k < count; ++k) {
        std::ifstream file(files[k], std::ios::binary);
        const std::vector<char> bytes{std::istreambuf_iterator<char>(file), {}};
        std::vector<uint32_t> room(bytes.size() / 4 + 1);  // A file lies at a multiple of 4.
        std::copy(bytes.begin(), bytes.end(), reinterpret_cast<char*>(room.data()));
        std::size_t needs = 0;
        char why[300]     = "the engine takes it";
        const auto fault  = eyes::pack::check<eyes::EyeDesign>({reinterpret_cast<const uint8_t*>(room.data()), bytes.size()}, &needs);
        if (fault) eyes::pack::tell(fault, why, sizeof why), ++faults;
        std::printf("%s: %s\n", files[k], why);
    }
    return faults != 0;
}
