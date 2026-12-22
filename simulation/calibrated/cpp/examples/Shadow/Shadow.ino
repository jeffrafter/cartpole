#include <CartpolePolicy.h>

// Synthetic observation only. No driver or sensor access.
cartpole::Policy policy;
void setup() {
  Serial.begin(115200);
  cartpole::Output result = policy.step({0, 0, 3.151592653589793, 0});
  Serial.println(result.acceleration, 6);
}
void loop() {}
