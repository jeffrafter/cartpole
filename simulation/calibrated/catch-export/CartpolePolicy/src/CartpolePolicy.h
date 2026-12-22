#pragma once
#include "CartpoleParameters.h"

namespace cartpole {
struct State {
  double x, v;          // metres from center, metres per second
  double theta, omega;  // continuous filtered radians from hanging, radians/s
};

enum class Phase { Swing, Balance, Stop };
struct Output {
  Phase phase;
  double request;       // requested acceleration, m/s^2
  double acceleration;  // bounded acceleration, m/s^2
};

class Policy {
 public:
  // Default to balance only. Full swing mode retries after a fall.
  explicit Policy(bool allowSwing = false) : swing(allowSwing) {}
  void reset();
  Output step(State state);  // exactly once per params::dt
 private:
  bool swing, stopped = false, caught = false;
  unsigned index = 0, samples = 0;
  double history[5] = {};
  double elapsed = 0, kickStart = 0, resting = 0, trim = 0;
  double lastError = 0, previous = 0;
  Output stop();
};
}  // namespace cartpole
