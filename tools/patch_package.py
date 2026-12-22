#!/usr/bin/env python3
"""Extend the demo package with garage lights, locks, Sonos metadata, and UniFi sensors."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "packages" / "demo_home.yaml"
text = PKG.read_text()

# --- helpers: garage lights, locks, extra security, audio grouping ---
old = """  exterior_path:
    name: Exterior Path Power
    icon: mdi:wall-sconce

  # Security zone toggles (ON = open / motion detected) — flip live in demos
"""
new = """  exterior_path:
    name: Exterior Path Power
    icon: mdi:wall-sconce
  garage_overhead:
    name: Garage Overhead Power
    icon: mdi:garage
  garage_exterior:
    name: Garage Exterior Power
    icon: mdi:outdoor-lamp

  # Locks (ON = locked). Swap to real lock.* entities later.
  front_door_locked:
    name: Front Door Locked
    icon: mdi:lock
    initial: true
  back_door_locked:
    name: Back Door Locked
    icon: mdi:lock-open-variant
    initial: false

  # Sonos-style grouping (ON = joined to Living Room)
  sonos_group_kitchen:
    name: Kitchen Joined
    icon: mdi:speaker-multiple
    initial: true
  sonos_group_bedroom:
    name: Bedroom Joined
    icon: mdi:speaker-multiple
    initial: true

  # Security zone toggles (ON = open / motion detected) — flip live in demos
"""
if old not in text:
    raise SystemExit("helper insert point missing")
text = text.replace(old, new, 1)

old = """  demo_motion_hall:
    name: Demo Hall Motion
    icon: mdi:motion-sensor
"""
new = """  demo_motion_hall:
    name: Demo Hall Motion
    icon: mdi:motion-sensor
  demo_garage_door_open:
    name: Demo Garage Door Open
    icon: mdi:garage-open
  demo_smoke_kitchen:
    name: Demo Kitchen Smoke
    icon: mdi:smoke-detector
  demo_water_leak:
    name: Demo Water Leak
    icon: mdi:water-alert
"""
if old not in text:
    raise SystemExit("security helper insert missing")
text = text.replace(old, new, 1)

old = """  exterior_path_ct:
    name: Exterior Path CT
    min: 2000
    max: 6500
    step: 1
    mode: box
    initial: 3200
"""
new = """  exterior_path_ct:
    name: Exterior Path CT
    min: 2000
    max: 6500
    step: 1
    mode: box
    initial: 3200
  garage_overhead_bri:
    name: Garage Overhead Brightness
    min: 0
    max: 255
    step: 1
    mode: slider
    initial: 180
  garage_overhead_ct:
    name: Garage Overhead CT
    min: 2000
    max: 6500
    step: 1
    mode: box
    initial: 4000
  garage_exterior_bri:
    name: Garage Exterior Brightness
    min: 0
    max: 255
    step: 1
    mode: slider
    initial: 160
  garage_exterior_ct:
    name: Garage Exterior CT
    min: 2000
    max: 6500
    step: 1
    mode: box
    initial: 3000
"""
if old not in text:
    raise SystemExit("garage brightness insert missing")
text = text.replace(old, new, 1)

text = text.replace("    initial: 35\n  kitchen_volume:", "    initial: 60\n  kitchen_volume:", 1)
text = text.replace("    initial: 25\n  bedroom_volume:", "    initial: 40\n  bedroom_volume:", 1)
text = text.replace("    initial: 20\n\n  # UniFi-style client count", "    initial: 30\n\n  # UniFi-style client count", 1)
text = text.replace("    initial: 12\n", "    initial: 24\n", 1)

old = """    initial: paused
  kitchen_playback:
"""
new = """    initial: playing
  kitchen_playback:
"""
if old not in text:
    raise SystemExit("playback initial missing")
text = text.replace(old, new, 1)

old = """input_text:
  living_room_track:
    name: Living Room Track
    initial: "Evening Playlist"
    max: 64
  kitchen_track:
    name: Kitchen Track
    initial: "Kitchen Radio"
    max: 64
  bedroom_track:
    name: Bedroom Track
    initial: "Rain Sounds"
    max: 64
"""
new = """input_text:
  living_room_track:
    name: Living Room Track
    initial: "The Chain"
    max: 64
  living_room_artist:
    name: Living Room Artist
    initial: "Fleetwood Mac"
    max: 64
  kitchen_track:
    name: Kitchen Track
    initial: "The Chain"
    max: 64
  kitchen_artist:
    name: Kitchen Artist
    initial: "Fleetwood Mac"
    max: 64
  bedroom_track:
    name: Bedroom Track
    initial: "The Chain"
    max: 64
  bedroom_artist:
    name: Bedroom Artist
    initial: "Fleetwood Mac"
    max: 64
"""
if old not in text:
    raise SystemExit("input_text block missing")
text = text.replace(old, new, 1)

# Garage lights after exterior_path light block. Find the media section marker.
garage_lights = r'''
      - default_entity_id: light.garage_overhead
        name: Garage Overhead
        unique_id: demo_light_garage_overhead
        icon: mdi:garage
        state: "{{ is_state('input_boolean.garage_overhead', 'on') }}"
        level: "{{ states('input_number.garage_overhead_bri') | int(0) }}"
        temperature_kelvin: "{{ states('input_number.garage_overhead_ct') | int(4000) }}"
        min_kelvin: 2000
        max_kelvin: 6500
        turn_on:
          - action: input_boolean.turn_on
            target:
              entity_id: input_boolean.garage_overhead
          - action: input_number.set_value
            target:
              entity_id: input_number.garage_overhead_bri
            data:
              value: "{{ brightness | default(states('input_number.garage_overhead_bri') | int(180)) }}"
          - action: input_number.set_value
            target:
              entity_id: input_number.garage_overhead_ct
            data:
              value: "{{ color_temp_kelvin | default(states('input_number.garage_overhead_ct') | int(4000)) }}"
        turn_off:
          - action: input_boolean.turn_off
            target:
              entity_id: input_boolean.garage_overhead
        set_level:
          - action: input_boolean.turn_on
            target:
              entity_id: input_boolean.garage_overhead
          - action: input_number.set_value
            target:
              entity_id: input_number.garage_overhead_bri
            data:
              value: "{{ brightness }}"
        set_temperature:
          - action: input_boolean.turn_on
            target:
              entity_id: input_boolean.garage_overhead
          - action: input_number.set_value
            target:
              entity_id: input_number.garage_overhead_ct
            data:
              value: "{{ color_temp_kelvin }}"

      - default_entity_id: light.garage_exterior
        name: Garage Exterior
        unique_id: demo_light_garage_exterior
        icon: mdi:outdoor-lamp
        state: "{{ is_state('input_boolean.garage_exterior', 'on') }}"
        level: "{{ states('input_number.garage_exterior_bri') | int(0) }}"
        temperature_kelvin: "{{ states('input_number.garage_exterior_ct') | int(3000) }}"
        min_kelvin: 2000
        max_kelvin: 6500
        turn_on:
          - action: input_boolean.turn_on
            target:
              entity_id: input_boolean.garage_exterior
          - action: input_number.set_value
            target:
              entity_id: input_number.garage_exterior_bri
            data:
              value: "{{ brightness | default(states('input_number.garage_exterior_bri') | int(160)) }}"
          - action: input_number.set_value
            target:
              entity_id: input_number.garage_exterior_ct
            data:
              value: "{{ color_temp_kelvin | default(states('input_number.garage_exterior_ct') | int(3000)) }}"
        turn_off:
          - action: input_boolean.turn_off
            target:
              entity_id: input_boolean.garage_exterior
        set_level:
          - action: input_boolean.turn_on
            target:
              entity_id: input_boolean.garage_exterior
          - action: input_number.set_value
            target:
              entity_id: input_number.garage_exterior_bri
            data:
              value: "{{ brightness }}"
        set_temperature:
          - action: input_boolean.turn_on
            target:
              entity_id: input_boolean.garage_exterior
          - action: input_number.set_value
            target:
              entity_id: input_number.garage_exterior_ct
            data:
              value: "{{ color_temp_kelvin }}"

'''
marker = "  # ---- Media players (Sonos-style zones) -----------------------------------"
if marker not in text:
    raise SystemExit("media marker missing")
text = text.replace(marker, garage_lights + marker, 1)

# Media metadata + skip controls
for zone in ("living_room", "kitchen", "bedroom"):
    text = text.replace(
        f"        media_artist: Demo Artist\n        media_album_name: Home Demo\n        media_play:",
        f"        media_artist: \"{{{{ states('input_text.{zone}_artist') }}}}\"\n"
        f"        media_album_name: Rumours\n"
        f"        media_next_track:\n"
        f"          - action: script.turn_on\n"
        f"            target:\n"
        f"              entity_id: script.sonos_next_track\n"
        f"        media_previous_track:\n"
        f"          - action: script.turn_on\n"
        f"            target:\n"
        f"              entity_id: script.sonos_previous_track\n"
        f"        media_play:",
        1,
    )

locks_and_sensors = r'''
  # ---- Locks (Alarm.com / smart lock cutover) -------------------------------
  - lock:
      - default_entity_id: lock.front_door
        name: Front Door
        unique_id: demo_lock_front_door
        state: "{{ 'locked' if is_state('input_boolean.front_door_locked', 'on') else 'unlocked' }}"
        lock:
          - action: input_boolean.turn_on
            target:
              entity_id: input_boolean.front_door_locked
        unlock:
          - action: input_boolean.turn_off
            target:
              entity_id: input_boolean.front_door_locked

      - default_entity_id: lock.back_door
        name: Back Door
        unique_id: demo_lock_back_door
        state: "{{ 'locked' if is_state('input_boolean.back_door_locked', 'on') else 'unlocked' }}"
        lock:
          - action: input_boolean.turn_on
            target:
              entity_id: input_boolean.back_door_locked
        unlock:
          - action: input_boolean.turn_off
            target:
              entity_id: input_boolean.back_door_locked

'''
marker = "  # ---- Security binary sensors ---------------------------------------------"
if marker not in text:
    raise SystemExit("binary sensor marker missing")
text = text.replace(marker, locks_and_sensors + marker, 1)

old = """      - default_entity_id: binary_sensor.house_perimeter_secure
        name: House Perimeter Secure
        unique_id: demo_binary_house_perimeter_secure
        device_class: safety
        icon: mdi:shield-check
        state: >-
          {{ is_state('binary_sensor.front_door', 'off')
             and is_state('binary_sensor.back_door', 'off')
             and is_state('binary_sensor.living_window', 'off') }}
"""
new = """      - default_entity_id: binary_sensor.garage_door
        name: Garage Door
        unique_id: demo_binary_garage_door
        device_class: garage_door
        icon: mdi:garage
        state: "{{ is_state('input_boolean.demo_garage_door_open', 'on') }}"

      - default_entity_id: binary_sensor.smoke_kitchen
        name: Kitchen Smoke
        unique_id: demo_binary_smoke_kitchen
        device_class: smoke
        icon: mdi:smoke-detector
        state: "{{ is_state('input_boolean.demo_smoke_kitchen', 'on') }}"

      - default_entity_id: binary_sensor.water_leak
        name: Water Leak
        unique_id: demo_binary_water_leak
        device_class: moisture
        icon: mdi:water-alert
        state: "{{ is_state('input_boolean.demo_water_leak', 'on') }}"

      - default_entity_id: binary_sensor.house_perimeter_secure
        name: House Perimeter Secure
        unique_id: demo_binary_house_perimeter_secure
        device_class: safety
        icon: mdi:shield-check
        state: >-
          {{ is_state('binary_sensor.front_door', 'off')
             and is_state('binary_sensor.back_door', 'off')
             and is_state('binary_sensor.living_window', 'off')
             and is_state('binary_sensor.garage_door', 'off') }}
"""
if old not in text:
    raise SystemExit("perimeter sensor missing")
text = text.replace(old, new, 1)

old = """      - default_entity_id: sensor.guest_wifi_status
        name: Guest Wi‑Fi Status
        unique_id: demo_sensor_guest_wifi_status
        icon: mdi:wifi
        state: "{{ 'On' if is_state('input_boolean.guest_wifi', 'on') else 'Off' }}"
"""
new = """      - default_entity_id: sensor.guest_wifi_status
        name: Guest Wi‑Fi Status
        unique_id: demo_sensor_guest_wifi_status
        icon: mdi:wifi
        state: "{{ 'On' if is_state('input_boolean.guest_wifi', 'on') else 'Off' }}"

      - default_entity_id: sensor.unifi_ap_online
        name: Access Points Online
        unique_id: demo_sensor_unifi_ap_online
        icon: mdi:access-point
        state: "3"

      - default_entity_id: sensor.unifi_ap_total
        name: Access Points Total
        unique_id: demo_sensor_unifi_ap_total
        icon: mdi:access-point
        state: "3"

      - default_entity_id: sensor.unifi_wan_download
        name: WAN Download
        unique_id: demo_sensor_unifi_wan_download
        icon: mdi:download
        unit_of_measurement: Mbps
        state: "412"

      - default_entity_id: sensor.unifi_wan_upload
        name: WAN Upload
        unique_id: demo_sensor_unifi_wan_upload
        icon: mdi:upload
        unit_of_measurement: Mbps
        state: "38"

      - default_entity_id: sensor.unifi_latency
        name: WAN Latency
        unique_id: demo_sensor_unifi_latency
        icon: mdi:timer-outline
        unit_of_measurement: ms
        state: "12"

      - default_entity_id: sensor.lights_on_count
        name: Lights On
        unique_id: demo_sensor_lights_on_count
        icon: mdi:lightbulb-group
        state: >-
          {{ [
            'light.living_room_ceiling','light.living_room_lamp_left','light.living_room_lamp_right',
            'light.kitchen_overhead','light.kitchen_undercabinet',
            'light.bedroom_ceiling','light.bedroom_bedside',
            'light.exterior_porch','light.exterior_path',
            'light.garage_overhead','light.garage_exterior'
          ] | select('is_state', 'on') | list | count }}
"""
if old not in text:
    raise SystemExit("guest wifi sensor missing")
text = text.replace(old, new, 1)

# Scripts: include garage lights in all-off / reset / scenes
text = text.replace(
    "            - light.exterior_path\n      - action: media_player.play_media",
    "            - light.exterior_path\n            - light.garage_overhead\n            - light.garage_exterior\n      - action: media_player.play_media",
    1,
)
text = text.replace(
    "            - light.exterior_path\n      - action: input_select.select_option\n        target:\n          entity_id: input_select.living_room_playback\n        data:\n          option: playing\n      - action: input_select.select_option\n        target:\n          entity_id: input_select.living_room_source\n        data:\n          option: TV Audio",
    "            - light.exterior_path\n            - light.garage_overhead\n            - light.garage_exterior\n      - action: input_select.select_option\n        target:\n          entity_id: input_select.living_room_playback\n        data:\n          option: playing\n      - action: input_select.select_option\n        target:\n          entity_id: input_select.living_room_source\n        data:\n          option: TV Audio",
    1,
)
text = text.replace(
    "            - light.exterior_path\n      - action: input_select.select_option\n        target:\n          entity_id: input_select.kitchen_playback\n        data:\n          option: playing\n      - action: input_select.select_option\n        target:\n          entity_id: input_select.kitchen_source\n        data:\n          option: Spotify\n      - action: input_text.set_value\n        target:\n          entity_id: input_text.kitchen_track\n        data:\n          value: Dinner Jazz",
    "            - light.exterior_path\n            - light.garage_overhead\n            - light.garage_exterior\n      - action: input_select.select_option\n        target:\n          entity_id: input_select.kitchen_playback\n        data:\n          option: playing\n      - action: input_select.select_option\n        target:\n          entity_id: input_select.kitchen_source\n        data:\n          option: Spotify\n      - action: input_text.set_value\n        target:\n          entity_id: input_text.kitchen_track\n        data:\n          value: Dinner Jazz",
    1,
)
text = text.replace(
    """            - light.exterior_porch
            - light.exterior_path
      - action: input_select.select_option
        target:
          entity_id:
            - input_select.living_room_playback
            - input_select.kitchen_playback
            - input_select.bedroom_playback
        data:
          option: "off"
""",
    """            - light.exterior_porch
            - light.exterior_path
            - light.garage_overhead
            - light.garage_exterior
      - action: input_select.select_option
        target:
          entity_id:
            - input_select.living_room_playback
            - input_select.kitchen_playback
            - input_select.bedroom_playback
        data:
          option: "off"
""",
    1,
)

old = """            - input_boolean.demo_motion_hall
            - input_boolean.guest_wifi
            - input_boolean.living_room_mute
            - input_boolean.kitchen_mute
            - input_boolean.bedroom_mute
      - action: light.turn_on
        target:
          entity_id: light.living_room_ceiling
        data:
          brightness: 180
          color_temp_kelvin: 3200
      - action: light.turn_on
        target:
          entity_id:
            - light.living_room_lamp_left
            - light.living_room_lamp_right
        data:
          brightness: 120
          color_temp_kelvin: 2700
      - action: light.turn_on
        target:
          entity_id: light.kitchen_overhead
        data:
          brightness: 200
          color_temp_kelvin: 3300
      - action: light.turn_on
        target:
          entity_id: light.kitchen_undercabinet
        data:
          brightness: 100
          color_temp_kelvin: 3600
      - action: light.turn_off
        target:
          entity_id:
            - light.bedroom_ceiling
            - light.bedroom_bedside
            - light.exterior_porch
            - light.exterior_path
      - action: input_select.select_option
        target:
          entity_id: input_select.living_room_playback
        data:
          option: paused
      - action: input_select.select_option
        target:
          entity_id: input_select.living_room_source
        data:
          option: Spotify
      - action: input_text.set_value
        target:
          entity_id: input_text.living_room_track
        data:
          value: Evening Playlist
      - action: input_number.set_value
        target:
          entity_id: input_number.living_room_volume
        data:
          value: 35
      - action: input_select.select_option
        target:
          entity_id: input_select.kitchen_playback
        data:
          option: idle
      - action: input_select.select_option
        target:
          entity_id: input_select.bedroom_playback
        data:
          option: "off"
      - action: input_number.set_value
        target:
          entity_id: input_number.unifi_client_count
        data:
          value: 12
"""
new = """            - input_boolean.demo_motion_hall
            - input_boolean.demo_garage_door_open
            - input_boolean.demo_smoke_kitchen
            - input_boolean.demo_water_leak
            - input_boolean.guest_wifi
            - input_boolean.living_room_mute
            - input_boolean.kitchen_mute
            - input_boolean.bedroom_mute
            - input_boolean.back_door_locked
      - action: input_boolean.turn_on
        target:
          entity_id:
            - input_boolean.front_door_locked
            - input_boolean.sonos_group_kitchen
            - input_boolean.sonos_group_bedroom
      - action: light.turn_on
        target:
          entity_id:
            - light.living_room_ceiling
            - light.living_room_lamp_left
            - light.living_room_lamp_right
        data:
          brightness: 180
          color_temp_kelvin: 3200
      - action: light.turn_off
        target:
          entity_id:
            - light.kitchen_overhead
            - light.kitchen_undercabinet
            - light.bedroom_ceiling
            - light.bedroom_bedside
            - light.exterior_porch
            - light.exterior_path
            - light.garage_overhead
            - light.garage_exterior
      - action: input_select.select_option
        target:
          entity_id: input_select.living_room_playback
        data:
          option: playing
      - action: input_select.select_option
        target:
          entity_id: input_select.living_room_source
        data:
          option: Spotify
      - action: input_text.set_value
        target:
          entity_id: input_text.living_room_track
        data:
          value: The Chain
      - action: input_text.set_value
        target:
          entity_id: input_text.living_room_artist
        data:
          value: Fleetwood Mac
      - action: input_number.set_value
        target:
          entity_id: input_number.living_room_volume
        data:
          value: 60
      - action: input_number.set_value
        target:
          entity_id: input_number.kitchen_volume
        data:
          value: 40
      - action: input_number.set_value
        target:
          entity_id: input_number.bedroom_volume
        data:
          value: 30
      - action: input_select.select_option
        target:
          entity_id: input_select.kitchen_playback
        data:
          option: playing
      - action: input_select.select_option
        target:
          entity_id: input_select.bedroom_playback
        data:
          option: playing
      - action: input_number.set_value
        target:
          entity_id: input_number.unifi_client_count
        data:
          value: 24
"""
if old not in text:
    raise SystemExit("demo_reset block missing")
text = text.replace(old, new, 1)

skip_scripts = r'''
  sonos_next_track:
    alias: Sonos Next Track
    icon: mdi:skip-next
    mode: queued
    sequence:
      - action: input_text.set_value
        target:
          entity_id: input_text.living_room_track
        data:
          value: >-
            {% set tracks = ['The Chain', 'You Make Loving Fun', "I Don't Want to Know", 'Oh Daddy', 'Gold Dust Woman', 'Second Hand News', 'Dreams', 'Never Going Back Again', "Don't Stop", 'Go Your Own Way', 'Songbird'] %}
            {% set i = tracks.index(states('input_text.living_room_track')) if states('input_text.living_room_track') in tracks else -1 %}
            {{ tracks[(i + 1) % (tracks | length)] }}
      - action: input_text.set_value
        target:
          entity_id: input_text.living_room_artist
        data:
          value: >-
            Fleetwood Mac

  sonos_previous_track:
    alias: Sonos Previous Track
    icon: mdi:skip-previous
    mode: queued
    sequence:
      - action: input_text.set_value
        target:
          entity_id: input_text.living_room_track
        data:
          value: >-
            {% set tracks = ['The Chain', 'You Make Loving Fun', "I Don't Want to Know", 'Oh Daddy', 'Gold Dust Woman', 'Second Hand News', 'Dreams', 'Never Going Back Again', "Don't Stop", 'Go Your Own Way', 'Songbird'] %}
            {% set i = tracks.index(states('input_text.living_room_track')) if states('input_text.living_room_track') in tracks else 0 %}
            {{ tracks[(i - 1) % (tracks | length)] }}
      - action: input_text.set_value
        target:
          entity_id: input_text.living_room_artist
        data:
          value: >-
            Fleetwood Mac

  sonos_join_whole_home:
    alias: Join Whole Home
    icon: mdi:speaker-multiple
    mode: single
    sequence:
      - action: input_boolean.turn_on
        target:
          entity_id:
            - input_boolean.sonos_group_kitchen
            - input_boolean.sonos_group_bedroom
      - action: input_select.select_option
        target:
          entity_id:
            - input_select.kitchen_playback
            - input_select.bedroom_playback
        data:
          option: "{{ states('input_select.living_room_playback') }}"
      - action: input_text.set_value
        target:
          entity_id: input_text.kitchen_track
        data:
          value: "{{ states('input_text.living_room_track') }}"
      - action: input_text.set_value
        target:
          entity_id: input_text.bedroom_track
        data:
          value: "{{ states('input_text.living_room_track') }}"

  sonos_ungroup:
    alias: Ungroup Speakers
    icon: mdi:speaker-off
    mode: single
    sequence:
      - action: input_boolean.turn_off
        target:
          entity_id:
            - input_boolean.sonos_group_kitchen
            - input_boolean.sonos_group_bedroom

'''
marker = "  simulate_device_join:"
if marker not in text:
    raise SystemExit("simulate_device_join missing")
text = text.replace(marker, skip_scripts + marker, 1)

# Alarm automation should also watch garage door
text = text.replace(
    """          - binary_sensor.living_window
          - binary_sensor.motion_hall
""",
    """          - binary_sensor.living_window
          - binary_sensor.garage_door
          - binary_sensor.motion_hall
          - binary_sensor.smoke_kitchen
          - binary_sensor.water_leak
""",
    1,
)

PKG.write_text(text)
print(f"patched {PKG} ({len(text.splitlines())} lines)")
