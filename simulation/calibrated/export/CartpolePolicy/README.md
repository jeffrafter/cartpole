# CartpolePolicy

This C++11 source library evaluates the paired cartpole policy. Arduino compiles it for the selected board. No model loader, MuJoCo runtime or heap allocation is needed on the device.

Open the Shadow example to evaluate one synthetic observation without motor access. The following is the equivalent call.

```cpp
#include <CartpolePolicy.h>

cartpole::Policy policy;  // retain this object between ticks

void evaluateSample() {
  cartpole::State sample = {0.0, 0.0, 3.151592653589793, 0.0};
  const auto result = policy.step(sample);
  if (result.phase == cartpole::Phase::Stop) return;
  // Log result.request and result.acceleration for comparison.
}
```

Call once every 5 ms with centered metres, signed metres/s, continuous filtered radians from hanging and filtered radians/s. Upright is π radians. Supply the alpha-beta estimates once. The policy handles its own five-tick swing history. The output is acceleration in m/s², before conversion to driver units. The limiter uses the previous bounded command as its estimate of previous acceleration.

Default mode latches Stop outside the upright guard. For shadow evaluation of swing-up and recovery, construct `cartpole::Policy policy(true);`. This mode can request a kick immediately and retry indefinitely. Both modes latch Stop on nonfinite input or out-of-range travel or velocity. Stop means the caller must handle a fault. Zero acceleration alone does not stop a moving cart. Reset state with `policy.reset()` only when starting a new run from rest.

This library has no motor or sensor access. Homing, axis calibration, actual rail clearance, watchdogs, bounded retries, independent stops and arming remain the caller's responsibility. Use shadow evaluation first. The parameter header records the policy, model and metadata hashes at export.
