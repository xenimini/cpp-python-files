#include <iostream>
#include <fstream>
#include <string>

int main() {
    std::ifstream in("tasks.txt");
    std::ofstream out("answers.txt");

    if (!in.is_open() || !out.is_open()) {
        std::cerr << "Cannot open files\n";
        return 1;
    }

    std::string line;
    while (std::getline(in, line)) {
        if (line.empty()) continue;

        try {
            long long num = std::stoll(line);
            long long result = num * num;
            out << result << "\n";
        }
        catch (...) {
            out << "ERROR\n";
        }
    }

    in.close();
    out.close();
    return 0;
}