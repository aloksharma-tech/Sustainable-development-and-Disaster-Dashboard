#include <iostream>
#include <cstdlib>

int main(int argc, char* argv[]) {
    int year;
    if(argc > 1) year = std::atoi(argv[1]);
    else year = 2030;
    int base = 8000000000;
    int pred = base + ((year - 2025) * 90000000); // ~90 million/year growth
    std::cout << pred << std::endl;
    return 0;
}
