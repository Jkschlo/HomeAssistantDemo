# Home Assistant demo dashboard

Dark landscape tablet dashboard matched to the mock Home screen, with expanded Lights, Security, Audio, Network, and Settings views.

## What to copy onto the Green

| Repo path | Destination |
|-----------|-------------|
| `packages/demo_home.yaml` | `/config/packages/demo_home.yaml` |
| `www/demo-cameras/*` | `/config/www/demo-cameras/` |
| `dashboards/home-pro.yaml` | Paste into the dashboard raw editor |

`configuration.yaml` needs:

```yaml
homeassistant:
  packages: !include_dir_named packages

frontend:
  themes: !include_dir_merge_named themes
```

Copy `themes/home_pro_dark.yaml` to `/config/themes/home_pro_dark.yaml`, restart, then set the tablet user theme to **home_pro_dark**.

## Marketplace cards

Install these from Settings → Marketplace, then hard-refresh:

- button-card
- card-mod
- layout-card
- Mushroom
- mini-media-player
- Kiosk Mode (optional, used by the `kiosk_mode:` block)

## Dashboard

1. Settings → Dashboards → Add dashboard. Title **Home**. URL **`home-pro`**.
2. Open it → ⋮ → Raw configuration editor → paste `dashboards/home-pro.yaml` → Save.
3. Tablet start URL: `http://<green-ip>:8123/home-pro/home`
4. Demo Reset is on Settings. Alarm code if prompted: `1234`.

## Cutover

Keep the same entity IDs when Lutron, Sonos, UniFi, and cameras are connected. Rename real entities to the mock IDs, or edit the card `entity:` fields.

| Surface | Mock IDs |
|---------|----------|
| Lights | `light.living_room_*`, `light.kitchen_*`, `light.bedroom_*`, `light.garage_*`, `light.exterior_*` |
| Audio | `media_player.living_room`, `media_player.kitchen`, `media_player.bedroom`. Home volume sliders use `input_number.living_room_volume`, `input_number.kitchen_volume`, and `input_number.bedroom_volume`, and the package keeps those helpers aligned with the players. |
| Locks / alarm | `lock.front_door`, `lock.back_door`, `alarm_control_panel.home_alarm` |
| Zones | `binary_sensor.front_door`, `back_door`, `garage_door`, `living_window`, `motion_hall`, `smoke_kitchen`, `water_leak` |
| Network | `sensor.unifi_wan_status`, `sensor.unifi_clients_online`, `sensor.unifi_ap_online`, `sensor.unifi_ap_total` |
| Cameras | `/local/demo-cameras/driveway-night.jpg` and the other stills now; overwrite those files or swap the cards to `picture-entity` later |

Alarm.com has no official Home Assistant integration. Keep the `alarm_control_panel` pattern and swap to Alarmo or a supported panel later.
