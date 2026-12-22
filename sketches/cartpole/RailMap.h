#pragma once
#include <math.h>
// Centered 1/16-step pulses, positive right. End values clamp outside ±300 mm.
// Upright inferred from the hanging encoder angle plus half a revolution.
namespace RailMap {
constexpr float upright[9] = {2744.7449f, 2744.4823f, 2744.4052f, 2744.2816f, 2744.1190f, 2744.0750f, 2744.0364f, 2743.9711f, 2743.9746f};
inline float uprightRaw(long x) {
  if (x <= -24000) return upright[0];
  if (x >= 24000) return upright[8];
  int i = (x + 24000) / 6000;
  float fraction = (x + 24000 - 6000*i) / 6000.0f;
  return upright[i] + fraction * (upright[i+1] - upright[i]);
}
// Current sketch convention for ANGLE_SIGN = -1. Apply exactly once.
inline float errorDeg(long x, int rawAngle) {
  return remainderf(rawAngle - uprightRaw(x), 4096.0f) * (360.0f / 4096.0f);
}
}
