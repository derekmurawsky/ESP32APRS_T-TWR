# Operating responsibly on a shared frequency

APRS in most of the world runs on a single shared frequency per region (144.390 MHz in
North America, 144.800 MHz across most of Europe, and so on). Every packet you
transmit uses airtime that every other station in radio range could have used instead.
None of the settings below are enforced by the firmware — they're operating practice,
and the responsibility is yours.

## Don't gate what you can't hear responsibly

An iGate with `INET2RF` enabled transmits based on internet traffic, not on anything
happening nearby. Before enabling it:

- **Set a tight APRS-IS filter** (`m/10` or similar — see the
  [iGate walkthrough](igate.md#4-set-an-aprs-is-filter-do-this-before-enabling-inet2rf))
  so you only gate traffic relevant to your local area, not the global feed.
- Consider whether the area already has RF coverage. If a well-placed digipeater
  already serves your area, another INET2RF gateway just adds duplicate transmissions.
- Never enable INET2RF as a way to "test that it works" without a filter in place
  first — you will transmit far more than you intend to.

## Digipeat only where it helps

A new digipeater is useful where there's a coverage gap — a valley, a fringe area, a
gap between two existing digipeaters. It's actively harmful where coverage is already
good: every extra digipeater that repeats the same packet is wasted airtime, and in a
dense area can cause a burst of near-simultaneous retransmissions ("WIDEn-N flooding")
that makes the channel less usable for everyone.

Before turning on `/digi`:

- Check existing coverage in your area (aprs.fi shows digipeaters and their range).
- Prefer height over power — a digipeater on a hill at low power usually beats one at
  high power in a valley, and causes less unnecessary distant retransmission.
- Keep `digi_delay` in mind if you know of a nearby digipeater that might key up on the
  same packet at the same instant.

## Beacon no more often than you need to

Every beacon is airtime spent. A parked vehicle doesn't need a 30-second update rate; a
fixed digipeater or iGate doesn't need to re-announce its position every minute.

- Use SmartBeaconing for anything mobile (see the [tracker walkthrough](tracker.md)) so
  the rate scales with actual movement instead of running a fixed short interval
  regardless of whether you're moving.
- For fixed stations (digipeater, iGate, weather), a position beacon every 10–30
  minutes is normal — you're not tracking, you're just occasionally reminding the
  network you're there.

## Keep paths short

A path like `WIDE1-1,WIDE2-1` is the standard default and is almost always the right
choice for a mobile station. Longer paths (`WIDE2-2`, stacking multiple generic
aliases) cause a packet to be repeated by more digipeaters across a wider area than
usually necessary, and multiply the airtime cost of every single beacon. Don't
increase path length to "make sure it gets through" — it usually makes things worse for
everyone else instead.

## Identify correctly

Use your own callsign and a distinguishing SSID for each role, not a shared or
made-up identity. Other operators use path callsigns to understand what's relaying
their traffic and to reach you if something's misbehaving — a station that's hard to
identify is a station nobody can help you fix.
