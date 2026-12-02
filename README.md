# Parcel Aggregator

<!-- ha-marketplace:exclude-start -->
[![Release](https://img.shields.io/github/v/release/ha-parcel-integrations/ha-parcel-aggregator.svg)](https://github.com/ha-parcel-integrations/ha-parcel-aggregator/releases)
[![Downloads](https://img.shields.io/github/downloads/ha-parcel-integrations/ha-parcel-aggregator/total.svg)](https://github.com/ha-parcel-integrations/ha-parcel-aggregator/releases)
[![Marketplace](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg)](https://hacs.xyz)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
<!-- ha-marketplace:exclude-end -->

> 💬 Questions or feedback? Join the discussion on the [Home Assistant community](https://community.home-assistant.io/t/packages-postnl-dhl-nl-dpd-and-gls-parcel-integration/112433/).

A Home Assistant custom integration that rolls up parcel counts, next-delivery timestamps, and parcel-event notifications from every installed [ha-parcel-integrations](https://ha-parcel-integrations.github.io/) carrier into a single set of sensors and a single unified event stream.

## Contents

- [Use cases](#use-cases)
- [How it works](#how-it-works)
- [Supported sources](#supported-sources)
- [Requirements](#requirements)
- [Installation](#installation)
- [Configuration](#configuration)
- [Options](#options)
- [Removal](#removal)
- [Sensors](#sensors)
- [Parcel status reference](#parcel-status-reference)
- [Events](#events)
- [Assist / voice support](#assist--voice-support)
- [Examples](#examples)
- [Known limitations](#known-limitations)
- [Disclaimer](#disclaimer)
- [Contributing](#contributing)
- [License](#license)

## Use cases

- A single dashboard card that shows how many parcels you expect today across every carrier without juggling per-carrier sensors.
- Carrier-agnostic automations — write one trigger like *"when any parcel is out for delivery"* instead of three per-carrier copies.
- Automations like *"announce when a parcel is awaiting pickup at a service point"* or *"remind me an hour before the earliest delivery"* that you write once and they cover every carrier.
- A unified parcel list you can iterate over in templates or custom cards.

## How it works

The aggregator does **not** talk to any carrier API itself. It reads the sensors and events the per-carrier integrations already publish and exposes:

- Summed count sensors with a per-carrier breakdown on the attributes
- A unified `parcel_aggregator_parcel_*` event stream so one automation can react to any carrier

Carriers you have not installed are silently skipped. If you add a carrier integration later, the aggregator picks up its sensors automatically — no reload needed.

## Supported sources

The aggregator reads every carrier integration in the
[**ha-parcel-integrations**](https://ha-parcel-integrations.github.io/) family —
see the [carrier list](https://ha-parcel-integrations.github.io/carriers/) for the
current, authoritative list. Any supported carrier you have installed is picked up
automatically; carriers you have not installed are silently skipped. New carriers
work without an update here.

## Requirements

- At least one of the supported carrier integrations installed and authenticated

<!-- ha-marketplace:exclude-start -->
## Installation

### Marketplace (recommended)

1. Open the Marketplace and search for **Parcel Aggregator**
2. Install it
3. Restart Home Assistant if it asks you to

Or click the button below to open it directly in the Marketplace:

[![Open your Home Assistant instance and open a repository inside the Marketplace.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=ha-parcel-integrations&repository=ha-parcel-aggregator&category=integration)

### Manual

1. Copy the `parcel_aggregator` folder into your `config/custom_components/` directory
2. Restart Home Assistant
<!-- ha-marketplace:exclude-end -->

## Configuration

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=parcel_aggregator)

Or set it up by hand:

1. Go to **Settings → Devices & Services → Add Integration**
2. Search for **Parcel Aggregator**
3. The entry is created immediately — no credentials needed

The aggregator discovers source entities at setup time and keeps watching the entity registry, so carrier integrations you add or remove later are picked up automatically.

## Options

This integration has no configurable options. It auto-discovers carrier source sensors (also when a carrier is installed later) and listens for state-change events from them.

## Removal

Standard HA removal applies: **Settings → Devices & Services → Parcel Aggregator → ⋮ → Delete**. No external cleanup is needed; deleting the config entry stops the state-change subscriptions and the event re-emit. The per-carrier integrations are not affected.

## Sensors

| Entity | Description |
|--------|-------------|
| `sensor.parcel_aggregator_incoming_parcels` | Sum of active incoming parcels across all carriers; merged parcel list on the `parcels` attribute |
| `sensor.parcel_aggregator_outgoing_parcels` | Sum of active outgoing parcels across all carriers; merged list on the `parcels` attribute |
| `sensor.parcel_aggregator_delivered_parcels` | Sum of recently delivered incoming parcels across all carriers (uses each carrier's own filter window); merged list on `parcels` |
| `sensor.parcel_aggregator_outgoing_delivered_parcels` | Sum of recently delivered outgoing parcels across all carriers; merged list on `parcels` |
| `sensor.parcel_aggregator_en_route_to_pickup_point` | Sum of parcels en route to a pickup point from carriers that expose this optional canonical source; merged list on `parcels` |
| `sensor.parcel_aggregator_awaiting_pickup` | Sum of parcels at a pickup point and ready for collection, from each carrier's `awaiting_pickup` sensor; merged list on `parcels` |
| `sensor.parcel_aggregator_next_delivery` | Earliest expected delivery datetime across all carriers; the matching parcel on the `parcel` attribute |

Every sensor exposes a `by_carrier` attribute with the per-carrier breakdown — handy for dashboard cards like "5 incoming (2 DHL · 3 PostNL)".

### Unified parcel shape

The `parcels` attribute on each summary sensor contains every parcel from every installed carrier in the carrier-agnostic shape:

| Key | Type | Meaning |
|---|---|---|
| `carrier` | string | The source carrier's display name (e.g. `"DHL"`, `"PostNL"`, …) — one value per installed carrier |
| `barcode` | string | Parcel tracking number |
| `sender` | string \| null | Sender name (e.g. webshop) |
| `receiver` | string \| null | Recipient name |
| `contents` | string \| null | What is in the parcel (several items joined `A; B`), when the carrier or shop reports it; absent from carriers that do not provide it yet |
| `status` | `ParcelStatus` | Canonical status — see the [status reference](#parcel-status-reference) |
| `raw_status` | string \| null | Original carrier-specific status string |
| `delivered` | bool | Whether the parcel has been delivered |
| `delivered_at` | ISO 8601 \| null | Delivery moment, if known |
| `planned_from` | ISO 8601 \| null | Expected delivery window start |
| `planned_to` | ISO 8601 \| null | Expected delivery window end |
| `pickup` | bool | Destined for a pickup point rather than a home address |
| `pickup_point` | string \| null | ServicePoint / Point / ParcelShop name when `pickup` is true |
| `url` | string \| null | Deep link to the parcel's tracking page |
| `weight` | float \| null | Parcel weight in kilograms. May be `null` depending on what the carrier exposes. |
| `dimensions` | dict \| null | Parcel dimensions in centimeters: `{length, width, height, text}` where `text` is a pre-formatted `"L x W x H cm"` string. May be `null` depending on the carrier. |
| `history` | list \| null | Ordered status timeline (oldest → newest), each entry `{timestamp, status, raw_status}`. `null` unless the source carrier integration has its **Parcel history** option enabled — it is opt-in and off by default on each carrier. |

The carrier-specific `raw` payload is omitted to keep attribute size small. Open the per-carrier sensor if you need the original payload.

## Parcel status reference

`status` on every parcel is one of the canonical `ParcelStatus` values below. Use these in your automations rather than carrier-specific raw strings — the raw value stays available on `raw_status` for power users.

| `status` | Meaning |
|---|---|
| `registered` | Carrier knows about the label but the parcel is not yet in transit |
| `in_transit` | Picked up; somewhere in the carrier's network |
| `out_for_delivery` | On the delivery vehicle today |
| `at_pickup_point` | Arrived at the chosen ServicePoint / PostNL Point / ParcelShop, ready to be collected |
| `delivered` | Handed over to the recipient, mailbox, neighbour, or picked up |
| `returning` | Failed delivery, on the way back to the sender |
| `problem` | Carrier reports an exception, intervention, or other issue |
| `unknown` | Raw status/category the carrier integration has not mapped yet |

Each carrier has its own raw-status mapping — see the per-carrier READMEs.

## Events

Unified events on the HA event bus let one automation react to changes from any carrier.

| Event | When | Payload |
|---|---|---|
| `parcel_aggregator_parcel_registered` | A carrier announces a new parcel | The full parcel dict (see the table above) |
| `parcel_aggregator_parcel_status_changed` | A known parcel's `status` value changes, except the final hop to delivered | Same payload plus `old_status` and `new_status` |
| `parcel_aggregator_parcel_delivered` | An incoming parcel is delivered | The full parcel dict |
| `parcel_aggregator_parcel_delivery_time_changed` | A known parcel's expected delivery time changes to a new value | Same payload plus `old_planned_from`, `new_planned_from`, `old_planned_to`, `new_planned_to` |
| `parcel_aggregator_outgoing_parcel_status_changed` | A known **outgoing** parcel (something you sent) changes status, except the final hop to delivered | Same payload plus `old_status` and `new_status` |
| `parcel_aggregator_outgoing_parcel_delivered` | An outgoing parcel reaches the recipient | The full parcel dict |

See [`examples/automations/`](examples/automations/) for ready-to-paste carrier-agnostic event automations.

## Assist / voice support

Asking Assist "which packages do I receive today" reads back the bucket sensor's bare *state* ("You will receive 1 package today"). A follow-up like "what is it?" used to get a generic non-answer, because the carrier/sender/status/expected-time details live in the `parcels` attribute, which Assist doesn't read out on its own. Parcel Aggregator ships a dedicated `ParcelAggregatorGetDetails` intent that answers with the full breakdown instead, e.g. *"You have 1 incoming parcel: a PostNL parcel from Bol.com, expected today between 14:00 and 16:00."* It covers the `incoming`, `delivered` and `awaiting_pickup` buckets, and only answers for a bucket whose sensor is exposed to the calling assistant.

`incoming` holds every active parcel, not just today's — a parcel arriving next week shows up here too. Rather than filtering (which would silently drop parcels that don't have a known ETA yet), each parcel's timing is always spelled out relative to today: *"expected today between 14:00 and 16:00"*, *"expected tomorrow around 09:00"*, or *"expected on Thursday around 10:00"* for anything further out.

**Languages**: 30 in total — see [`assist_strings/`](custom_components/parcel_aggregator/assist_strings/) for the full list, matching every language already used somewhere in the [ha-parcel-integrations](https://ha-parcel-integrations.github.io/) suite plus the languages of Shopee Xpress's markets. This is a private file format rather than Home Assistant's own `strings.json`/`translations/` system, since hassfest validates those against a fixed schema that has no room for a custom "assist" category. Adding another language is a translation-file contribution, not a code change. Beyond en/nl these are machine-translated starting points, not reviewed by native speakers — corrections welcome.

How you trigger it depends on your Assist agent:

- **LLM-based Assist agent** (OpenAI, Google Generative AI, a local LLM, …): nothing to configure. The integration registers an LLM tool automatically once a bucket sensor is exposed, so a natural follow-up question like "what is it?" just works. Requires Home Assistant 2026.8 or newer — on older cores this tool is silently unavailable, with no impact on the rest of the integration.
- **Built-in (free, local) Assist agent**: this agent matches fixed sentence patterns, which a custom integration cannot register on your behalf. Copy [`examples/custom_sentences/en/parcel_aggregator.yaml`](examples/custom_sentences/en/parcel_aggregator.yaml) (or the [Dutch version](examples/custom_sentences/nl/parcel_aggregator.yaml)) into `config/custom_sentences/<language>/`, then restart Home Assistant or reload custom sentences from **Developer Tools → YAML**. Feel free to add your own phrasings — the shipped list is a starting point, not exhaustive.

## Examples

Ready-to-paste carrier-agnostic automations live in [`examples/`](examples/).

### Community Lovelace cards

Third-party cards that work with these sensors:

- [jonisnet/ha-parcel-card](https://github.com/jonisnet/ha-parcel-card)
- [klaptafel/ha-package-tracker-card](https://github.com/klaptafel/ha-package-tracker-card)

## Known limitations

- The `next_delivery` timestamp is only as precise as the underlying carrier exposes. DPD gives a day window (midnight to midnight) until Follow My Parcel fires shortly before delivery — then it narrows to an hour window. Use it for "today/tomorrow" alerts rather than counting on precise hour windows being available all day.
- `en_route_to_pickup_point` and `awaiting_pickup` only include carriers that expose the matching sensor. Every carrier that can report a parcel as arrived at a pickup point has an `awaiting_pickup` sensor; `en_route_to_pickup_point` is optional, so a carrier that can't tell a pickup-point parcel apart before it arrives only shows it under incoming.

## Disclaimer

This is an independent, community-built project. It is not affiliated with, endorsed by, sponsored by, or supported by any parcel carrier, Home Assistant, or any other third party referenced in this project.

All third-party trademarks, trade names, product names, logos, and other brand assets are the property of their respective owners. References to them are solely to identify the relevant carrier or service and do not imply affiliation, sponsorship, or endorsement. Nothing in this project grants or implies any licence or right to use third-party brand assets.

This integration does not contact any carrier itself; it only combines the parcels your installed carrier integrations already report inside Home Assistant, and this project operates no servers of its own. Use is at your own risk; see the [licence](LICENSE) for warranty limitations.

## Contributing

Pull requests and issues are welcome. Please open an issue before submitting a large change.

## License

MIT
