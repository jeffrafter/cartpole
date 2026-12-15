#include <CartpolePolicy.h>
#include <iostream>
#include <iomanip>
#include <limits>
using namespace cartpole;
int main() {
  Policy balance;
  const State down = {0,0,0,0}, up = {0,0,3.141592653589793,0};
  if (balance.step(down).phase != Phase::Stop || balance.step(up).phase != Phase::Stop) return 1;
  balance.reset();
  if (balance.step(up).phase != Phase::Balance ||
      balance.step({params::travel+.001,0,0,0}).phase != Phase::Stop) return 2;
  balance.reset();
  if (balance.step({0,0,std::numeric_limits<double>::quiet_NaN(),0}).phase != Phase::Stop) return 3;
  Policy policy(true);
  State s;
  std::cout << std::setprecision(17);
  while (std::cin >> s.x >> s.v >> s.theta >> s.omega) {
    const Output out = policy.step(s);
    if (out.phase == Phase::Stop) return 4;
    std::cout << out.request << " " << out.acceleration << " " << (out.phase==Phase::Balance) << "\n";
  }
}
