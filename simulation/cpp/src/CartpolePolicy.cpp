#include "CartpolePolicy.h"
#include <cmath>

namespace cartpole {
using namespace params;
void Policy::reset() { *this = Policy(swing); }

Output Policy::stop() {
  stopped = true;
  return {Phase::Stop, 0, 0};
}

Output Policy::step(State s) {
  if (stopped || !std::isfinite(s.x) || !std::isfinite(s.v) ||
      !std::isfinite(s.theta) || !std::isfinite(s.omega) ||
      std::abs(s.x) > travel || std::abs(s.v) > speed) return stop();

  constexpr double pi = 3.14159265358979323846;
  const double error = std::remainder(s.theta - pi, 2*pi);
  const double angle = std::abs(error);
  double swingRate = s.omega;
  if (samples == 5) {
    swingRate = .85 * ((s.theta - history[index]) / (5*dt)) + .15*s.omega;
  } else {
    ++samples;
  }
  history[index] = s.theta;
  index = (index+1)%5;

  if (!swing) {
    if (angle > guard) return stop();
    caught = true;
  } else if (angle > guard) {
    caught = false;
  } else if (angle < std::fmin(angle_gate, guard) &&
             std::abs(swingRate + std::sqrt(gravityScale)*error) < .65) {
    caught = true;
  }

  double request;
  if (caught) {
    trim = 0;
    request = kX*s.x + kV*s.v + kAngle*error + kRate*s.omega;
  } else {
    if (elapsed > 0 && error*lastError < 0 && angle < .1)
      trim = std::fmin(.25, trim+.065);
    else if (elapsed > 0 && angle < 1.2 && std::abs(swingRate) < .15)
      trim = std::fmax(0., trim-.01);

    const double cosine = std::cos(s.theta);
    const double gap = 1 + cosine - swingRate*swingRate/(2*gravityScale) + margin - trim;
    request = brake * (pump*std::sin(s.theta)*gap - center*s.x - s.v);
    resting = cosine > .99 && std::abs(swingRate)<.15 && std::abs(s.v)<.03 ? resting+dt : 0;
    if (resting > .4) {
      kickStart = elapsed;
      resting = 0;
    }
    if (elapsed-kickStart < .1) request += kick;
  }
  lastError = error;
  elapsed += dt;
  if (s.x*s.v > 0 && std::abs(s.x)+s.v*s.v/(2*accel)+std::abs(s.v)*railLead > travel-railReserve)
    request = -std::copysign(accel*2, s.v);
  if (!std::isfinite(request)) return stop();

  // Reserve velocity to ramp acceleration back to zero.
  double a = std::fmin(previous+slew, std::fmin(accel,
             std::fmax(previous-slew, std::fmax(-accel, request))));
  for (int i=1; i<=rampTicks; ++i) {
    const double factor = 1/(i*dt), offset = (i-1)*slew/2;
    a = std::fmin((speed-s.v)*factor+offset, std::fmax(-(speed+s.v)*factor-offset, a));
  }
  previous = a;
  return {caught ? Phase::Balance : Phase::Swing, request, a};
}
}  // namespace cartpole
