# Southpool for Home Assistant

See what electricity costs on the exchange right now, and what it will cost in the coming hours. Covers Slovenia, Hungary and Serbia.

![BSP SouthPool logo](https://raw.githubusercontent.com/MysteriousWolf/southpool-hass/main/resources/logo.svg)

<!-- ha-marketplace:exclude-start -->
[![Installs][installs-badge]][analytics]
[![Release][release-badge]][releases]
[![License][license-badge]](LICENSE)
<!-- ha-marketplace:exclude-end -->

You can use it to:

- show today's prices on a dashboard
- charge the car or heat water when electricity is cheap
- get a message when the price goes above or below a limit

It is free and needs no account.

> [!NOTE]
> These are day-ahead exchange prices. Your electricity bill also includes grid fees, taxes and your supplier's margin.

<!-- ha-marketplace:exclude-start -->
## Installation

You need Home Assistant 2026.3 or later.

[![Open your Home Assistant instance and open this repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)][install]

1. Select the button above. It opens the Marketplace, or HACS if your Home Assistant is older than 2026.11.
2. Download the integration.
3. Restart Home Assistant if it asks you to.

To install it by hand, copy the `custom_components/southpool` folder into the `custom_components` folder of your Home Assistant configuration and restart.
<!-- ha-marketplace:exclude-end -->

## Setup

[![Open your Home Assistant instance and start setting up Southpool.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=southpool)

Or go to **Settings > Devices & services > Add integration** and search for **Southpool**.

Choose your country and keep the other settings as they are. To follow more than one country, add the integration again.

## Sensors

There are two sets of sensors: one for each 15 minutes and one for each hour. The hourly ones have "Hourly" in their name.

| Sensor | What it shows |
| --- | --- |
| Price | The price right now, in EUR/MWh. Divide by 1000 to get EUR/kWh |
| Baseload Price | The average price of the whole day, in EUR/MWh |
| Traded Volume | How much electricity was traded for this period, in MWh |
| Timestamp | When the current period started |
| Quarter Hour or Hourly Hour | The number of the current period in the day, starting at 1 |
| Status | Whether the exchange marks the price as final |

### Upcoming prices

Every sensor has a `forecast_48h` attribute. It lists the values from now until the last published period. The first value is the current one. The start times are in the same attribute of the Timestamp sensor, in the same order.

The exchange publishes prices one day at a time. Tomorrow's prices appear once it has published them, usually around the middle of the day.

### Example: is electricity cheap now?

This template is true when the current price is among the cheapest quarter of the known upcoming prices. Replace the entity ID with your own.

```jinja
{% set price = states('sensor.southpool_si_price') | float %}
{% set upcoming = state_attr('sensor.southpool_si_price', 'forecast_48h') | sort %}
{{ price <= upcoming[upcoming | length // 4] }}
```

## Settings

To change these later, open the integration and select the gear icon.

| Setting | What it does |
| --- | --- |
| Update interval | How often the sensors move on to the current price. 15 minutes suits almost everyone |
| Sensor intervals | Whether you want the 15-minute sensors, the hourly ones, or both |
| DST correction | Follows summer and winter time. Leave it on unless the times are wrong for you |
| Time offset | Shifts all times by a number of hours. Normally 0 |

To change the country, remove the integration and add it again.

## Good to know

- New prices are downloaded once an hour, no matter how often the sensors update.
- If the price service is down, the sensors keep working with the prices already downloaded. The integration waits longer after each failed attempt, so it does not overload the service.
- On the day the clocks go back, the extra hour is not shown correctly.

## Help

Found a problem or have an idea? [Open an issue](https://github.com/MysteriousWolf/southpool-hass/issues).

## Data and terms

The prices come from [HUPX Labs](https://labs.hupx.hu), which publishes them for three exchanges: BSP Energy Exchange (Slovenia), HUPX (Hungary) and SEEPEX (Serbia). The [HUPX terms of use](https://labs.hupx.hu/about_us/website_terms) apply. They allow personal, non-commercial use only.

This is an unofficial project. It is not affiliated with or endorsed by any of these companies. The logos belong to their owners, see [`resources/README.md`](resources/README.md).

The code is available under the [MIT license](LICENSE).

[analytics]: https://analytics.home-assistant.io/custom_integrations.json
[install]: https://my.home-assistant.io/redirect/hacs_repository/?owner=MysteriousWolf&repository=southpool-hass&category=integration
[installs-badge]: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fanalytics.home-assistant.io%2Fcustom_integrations.json&query=%24.southpool.total&label=known%20installs&color=41BDF5&logo=homeassistant&logoColor=white
[license-badge]: https://img.shields.io/github/license/MysteriousWolf/southpool-hass
[release-badge]: https://img.shields.io/github/v/release/MysteriousWolf/southpool-hass
[releases]: https://github.com/MysteriousWolf/southpool-hass/releases
