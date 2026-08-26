# Walkthrough: set up a digipeater

A digipeater listens on RF and retransmits packets whose path asks to be relayed,
extending the range of trackers and other stations that can't reach an iGate directly.
Running one responsibly matters more than running one at all — read
[good neighbor practices](good-neighbor.md) alongside this page, especially before
turning one on somewhere with existing APRS coverage.

**You need:** a licensed callsign, an SSID for this role (digipeater conventionally
uses a low SSID like `-1` or `-3`), and — ideally — a good RF vantage point (height
matters far more than power for a digipeater).

## 1. Confirm the radio is set up

As with any role, `/radio` needs the correct RF Type and a legal frequency, with
`RF Enable` on, before the digipeater can transmit.

## 2. Understand what the firmware actually digipeats

Go to **`/digi`**. Before touching settings, it helps to know what the digipeat engine
does with an incoming packet's path, since the behavior is standard APRS but easy to
get wrong:

- **`WIDEn-N`** — the standard "generic" path. The digipeater decrements N; if this was
  the last hop (N reaches 0), it substitutes its own callsign-SSID into the path so
  the packet shows it was relayed. If more hops remain, it substitutes itself as a used
  hop and leaves the reduced `WIDEn-(N-1)` for the next digipeater to consume.
- **`TRACEn-N`** — like WIDEn-N, but always inserts the digipeater's callsign as a new
  path element on every hop (a full trace of every station that touched the packet),
  rather than just marking the generic alias used.
- **`RELAY`, `GATE`, `ECHO`** — legacy/special aliases, substituted with the
  digipeater's own call and treated as a single, immediate hop.
- **`RFONLY`** — marks the hop as consumed without inserting the digipeater's call.
  Used to keep a packet on RF only.
- A path entry that already matches this digipeater's own callsign+SSID is treated as
  "already digipeated by me" and is not repeated again — this stops the same packet
  looping back through the same digipeater.
- Packets from source call `NOCALL` or `MYCALL`, or that already carry a `qA` or `TCP`
  path element (meaning they came from the internet via an iGate), are dropped outright
  — a digipeater's job is RF-to-RF relay, not re-injecting internet traffic onto RF.

None of this is configurable — it's a fixed, standards-compliant implementation. What
you configure is identity, timing, and whether the digipeater also beacons its own
position.

## 3. Set identity

- **My Call** — your callsign.
- **My SSID** — the SSID other stations will see this digipeater relay under.
- **Path** — the outgoing path used when this digipeater beacons *its own* position
  (see step 5), not the path logic used for relaying others' packets, which is fixed as
  described above.

## 4. Set the relay delay

**Digi Delay** (`digiDelay`, milliseconds) inserts a short pause before retransmitting
a relayed packet. On a single, isolated digipeater this can stay at `0`. If you're
aware of another digipeater nearby that might also hear and relay the same packet at
the same instant, a small stagger (a few hundred ms) reduces the chance of two
digipeaters colliding on the air at once.

## 5. Decide whether the digipeater beacons its own position

A digipeater doesn't have to announce itself, but doing so helps other operators
understand why their packets are being relayed and lets them see it on a map:

- **Beacon Enable** — turn on position beaconing for this role.
- **Position source** — fixed lat/lon (typical for a digipeater — these are usually
  installed at a fixed site) or GNSS.
- **Position Interval** — how often to beacon, in seconds. A digipeater's position
  rarely changes, so an interval of 10–30 minutes (600–1800s) is normal — there's no
  need to beacon a fixed site as often as a moving tracker.
- **Symbol** — pick something that reads as "digipeater" (a diamond is conventional)
  rather than reusing your tracker's icon.

## 6. Enable and apply

Check **Digi Enable**, click **Apply**, and reboot from `/system` if needed.

## 7. Verify

- **`/dashboard`** or **`/lastHeard`** — watch for packets arriving with your
  digipeater's callsign-SSID newly inserted into the path, confirming a relay actually
  happened.
- Ask another local operator to send a test packet with `WIDE1-1` in the path from
  somewhere your digipeater can hear but a receiving station can't directly — you
  should see it relayed.
- If you also beacon position (step 5) and have internet-side visibility (your own or
  someone else's iGate hearing you), confirm the digipeater itself shows up on aprs.fi.

## Common issues

| Symptom | Likely cause |
| --- | --- |
| Nothing gets relayed | Digi not enabled, RF disabled on `/radio`, or no stations nearby are using a path this digipeater consumes (`WIDEn-N`, `TRACEn-N`, etc.) |
| Same packet relayed repeatedly / heard looping | Two digipeaters with the *same* callsign+SSID on air — path de-duplication depends on that combination being unique |
| Internet traffic showing up relayed onto RF | Should not happen — packets carrying `qA`/`TCP` path elements are dropped; if you see this, check whether another device on the same frequency is doing it, not this firmware |
