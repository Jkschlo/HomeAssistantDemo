#!/usr/bin/env python3
"""Generate the dark tablet Home Pro Lovelace YAML."""

from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "dashboards" / "home-pro.yaml"

BG = "#070e1a"
CARD = "#10192b"
INNER = "#162033"
BORDER = "#1d2c44"
TEXT = "#f4f7fb"
MUTED = "#9aabc4"
BLUE = "#3b82f6"
ACTIVE = "#2f6fed"
GREEN = "#22c55e"

VIEW_STYLE = f"""
      :host, hui-view, hui-panel-view, #view, .container {{
        background: {BG} !important;
        color: {TEXT} !important;
        --primary-text-color: {TEXT};
        --secondary-text-color: {MUTED};
        --disabled-text-color: #7d8ba3;
        --primary-background-color: {BG};
        --lovelace-background: {BG};
        --card-background-color: {CARD};
        --ha-card-background: {CARD};
        --mdc-theme-text-primary-on-background: {TEXT};
        --mdc-theme-text-secondary-on-background: {MUTED};
        --mdc-theme-on-surface: {TEXT};
      }}
"""

CARD_SHELL = f"""
                      ha-card {{
                        background: {CARD} !important;
                        --ha-card-background: {CARD};
                        border-radius: 22px;
                        border: 1px solid {BORDER};
                        box-shadow: none;
                        padding: 14px 16px 16px;
                        height: 100%;
                        overflow: hidden;
                      }}
                      #root, #root > * {{
                        height: 100%;
                        color: {TEXT};
                        --primary-text-color: {TEXT};
                        --secondary-text-color: {MUTED};
                      }}
"""

INNER_CARD = f"""                  ha-card {{
                    background: {CARD} !important;
                    border-radius: 18px;
                    border: 1px solid {BORDER};
                    box-shadow: none;
                    color: {TEXT};
                    --primary-text-color: {TEXT};
                    --secondary-text-color: {MUTED};
                  }}
"""


def rail(active: str) -> str:
    items = [
        ("home", "Home", "mdi:home"),
        ("lights", "Lights", "mdi:lightbulb-outline"),
        ("security", "Security", "mdi:shield-check-outline"),
        ("audio", "Audio", "mdi:music"),
        ("network", "Network", "mdi:chart-bar"),
        ("settings", "Settings", "mdi:cog-outline"),
    ]
    cards = [
        f"""              - type: custom:button-card
                icon: mdi:home
                show_name: false
                show_icon: true
                tap_action:
                  action: navigate
                  navigation_path: /home-pro/home
                styles:
                  card:
                    - background: transparent
                    - box-shadow: none
                    - border: none
                    - height: 52px
                    - margin: 6px 0 10px
                  icon:
                    - color: {BLUE}
                    - width: 30px
"""
    ]
    for path, name, icon in items:
        is_active = path == active
        bg = ACTIVE if is_active else "transparent"
        weight = "700" if is_active else "500"
        cards.append(
            f"""              - type: custom:button-card
                name: {name}
                icon: {icon}
                show_name: true
                show_icon: true
                tap_action:
                  action: navigate
                  navigation_path: /home-pro/{path}
                styles:
                  card:
                    - background-color: '{bg}'
                    - border-radius: 14px
                    - box-shadow: none
                    - border: none
                    - padding: 10px 12px
                    - height: 46px
                    - margin: 3px 10px
                  grid:
                    - grid-template-areas: '"i n"'
                    - grid-template-columns: 26px 1fr
                    - align-items: center
                  icon:
                    - color: '#ffffff'
                    - width: 20px
                  name:
                    - color: '#ffffff'
                    - font-size: 14px
                    - font-weight: '{weight}'
                    - justify-self: start
                    - padding-left: 8px
"""
        )
    cards.append(
        """              - type: picture
                image: /local/demo-cameras/logos.png
                tap_action:
                  action: none
                card_mod:
                  style: |
                    ha-card {
                      background: transparent;
                      box-shadow: none;
                      border: none;
                      margin: auto 8px 12px;
                    }
                    img {
                      width: 112px;
                      max-width: 100%;
                      height: auto;
                      margin: 0 auto;
                      display: block;
                    }
"""
    )
    return f"""        - type: custom:mod-card
          view_layout:
            grid-area: rail
          card_mod:
            style: |
              ha-card {{
                background: {BG} !important;
                --ha-card-background: {BG};
                border: none;
                box-shadow: none;
                border-radius: 0;
                height: 100%;
                overflow: hidden;
              }}
              #root {{
                height: 100%;
                display: flex;
                flex-direction: column;
              }}
          card:
            type: vertical-stack
            cards:
{''.join(cards)}"""


def header(title: str) -> str:
    return f"""            - type: horizontal-stack
              cards:
                - type: custom:button-card
                  name: {title}
                  icon: mdi:chevron-down
                  show_icon: true
                  show_name: true
                  tap_action:
                    action: none
                  styles:
                    card:
                      - background: transparent
                      - box-shadow: none
                      - border: none
                      - height: 48px
                    grid:
                      - grid-template-areas: '"n i"'
                      - grid-template-columns: 1fr 18px
                    name:
                      - color: '{TEXT}'
                      - font-size: 26px
                      - font-weight: '650'
                      - justify-self: start
                    icon:
                      - color: '{MUTED}'
                      - width: 18px
                - type: markdown
                  content: >
                    {{{{ now().strftime('%a, %b %d') }}}}&nbsp;&nbsp;{{{{ now().strftime('%-I:%M %p') }}}}
                  card_mod:
                    style: |
                      ha-card {{
                        background: transparent;
                        box-shadow: none;
                        border: none;
                        color: {TEXT};
                        font-size: 14px;
                        text-align: right;
                        padding-top: 12px;
                      }}
                      ha-markdown {{
                        padding: 0 8px !important;
                        color: {TEXT} !important;
                      }}
                - type: custom:button-card
                  entity: sensor.unifi_wan_status
                  icon: mdi:wifi
                  show_name: false
                  tap_action:
                    action: navigate
                    navigation_path: /home-pro/network
                  styles:
                    card:
                      - background: transparent
                      - box-shadow: none
                      - border: none
                      - height: 48px
                      - width: 42px
                    icon:
                      - width: 22px
                      - color: |
                          [[[
                            return entity.state === 'Connected' ? '#e8eef8' : '#e35d5d';
                          ]]]
                - type: custom:button-card
                  icon: mdi:cog-outline
                  show_name: false
                  tap_action:
                    action: navigate
                    navigation_path: /home-pro/settings
                  styles:
                    card:
                      - background: transparent
                      - box-shadow: none
                      - border: none
                      - height: 48px
                      - width: 42px
                    icon:
                      - color: '#d5deea'
                      - width: 22px
"""


def room_round(name: str, icon: str, lights: list[str]) -> str:
    ids = ", ".join(f"'{x}'" for x in lights)
    triggers = "\n".join(f"                              - {x}" for x in lights)
    entities = "\n".join(f"                                - {x}" for x in lights)
    return f"""                          - type: custom:button-card
                            entity: {lights[0]}
                            name: {name}
                            icon: {icon}
                            show_name: true
                            show_icon: true
                            show_state: false
                            triggers_update:
{triggers}
                            tap_action:
                              action: call-service
                              service: light.toggle
                              service_data:
                                entity_id:
{entities}
                            hold_action:
                              action: more-info
                            styles:
                              card:
                                - background: transparent
                                - box-shadow: none
                                - border: none
                                - padding: 2px 0 0
                                - overflow: visible
                              img_cell:
                                - background-color: '{INNER}'
                                - border-radius: 50%
                                - width: 78px
                                - height: 78px
                                - margin: 0 auto
                                - border: |
                                    [[[
                                      return [{ids}].some(id => states[id] && states[id].state === 'on') ? '3px solid #4d8dff' : '2px solid #2a364c';
                                    ]]]
                                - box-shadow: |
                                    [[[
                                      return [{ids}].some(id => states[id] && states[id].state === 'on') ? '0 0 0 6px rgba(77,141,255,.22), 0 0 26px rgba(77,141,255,.85)' : 'none';
                                    ]]]
                              icon:
                                - width: 32px
                                - color: |
                                    [[[
                                      return [{ids}].some(id => states[id] && states[id].state === 'on') ? '#ffffff' : '#c5d0e0';
                                    ]]]
                              name:
                                - color: '{TEXT}'
                                - font-size: 13px
                                - font-weight: '500'
                                - margin-top: 8px
                                - white-space: normal
                                - line-height: 1.15
                                - overflow: visible
"""


def lock_tile(name: str, lock: str) -> str:
    return f"""                          - type: custom:button-card
                            entity: {lock}
                            name: {name}
                            show_name: true
                            show_icon: true
                            show_state: false
                            show_label: true
                            label: |
                              [[[
                                return entity.state === 'locked' ? 'Lock' : 'Unlock';
                              ]]]
                            icon: |
                              [[[
                                return entity.state === 'locked' ? 'mdi:lock' : 'mdi:lock-open-variant';
                              ]]]
                            tap_action:
                              action: call-service
                              service: |
                                [[[
                                  return entity.state === 'locked' ? 'lock.unlock' : 'lock.lock';
                                ]]]
                              service_data:
                                entity_id: {lock}
                            hold_action:
                              action: more-info
                            styles:
                              card:
                                - background-color: '{INNER}'
                                - border-radius: 16px
                                - border: 1px solid #24344c
                                - box-shadow: none
                                - height: 100%
                                - min-height: 132px
                                - padding: 14px 8px
                              icon:
                                - width: 28px
                                - color: |
                                    [[[
                                      return entity.state === 'locked' ? '#e8eef8' : '#f0c56d';
                                    ]]]
                              name:
                                - color: '{TEXT}'
                                - font-size: 13px
                                - white-space: normal
                                - margin-top: 10px
                              label:
                                - color: '{MUTED}'
                                - font-size: 12px
"""


def volume_row(zone: str, label: str) -> str:
    return f"""                              - type: horizontal-stack
                                cards:
                                  - type: custom:mushroom-number-card
                                    entity: input_number.{zone}_volume
                                    name: {label}
                                    icon: mdi:volume-high
                                    display_mode: slider
                                    card_mod:
                                      style:
                                        .: |
                                          ha-card {{
                                            background: transparent !important;
                                            box-shadow: none;
                                            border: none;
                                            padding: 0;
                                            --icon-size: 26px;
                                          }}
                                        mushroom-state-info$: |
                                          .primary {{
                                            color: {TEXT} !important;
                                            font-size: 13px !important;
                                          }}
                                          .secondary {{
                                            display: none !important;
                                          }}
                                  - type: custom:button-card
                                    entity: input_number.{zone}_volume
                                    show_icon: false
                                    show_name: true
                                    name: |
                                      [[[
                                        return Math.round(entity.state) + '%';
                                      ]]]
                                    tap_action:
                                      action: more-info
                                    styles:
                                      card:
                                        - background: transparent
                                        - box-shadow: none
                                        - border: none
                                        - width: 46px
                                        - height: 42px
                                      name:
                                        - color: '{TEXT}'
                                        - font-size: 13px
                                        - justify-self: end
"""


def view_shell(title: str, path: str, icon: str, body: str, active: str) -> str:
    return f"""- title: {title}
  path: {path}
  icon: {icon}
  panel: true
  card_mod:
    style: |
      :host {{
        background: {BG} !important;
        color: {TEXT} !important;
        --primary-background-color: {BG};
        --lovelace-background: {BG};
        --card-background-color: {CARD};
        --ha-card-background: {CARD};
        --primary-text-color: {TEXT};
      }}
  cards:
    - type: custom:layout-card
      layout_type: custom:grid-layout
      card_mod:
        style: |
          :host, #root, ha-card {{
            background: {BG} !important;
            color: {TEXT};
            --primary-text-color: {TEXT};
            --secondary-text-color: {MUTED};
            --card-background-color: {CARD};
            --lovelace-background: {BG};
          }}
      layout:
        grid-template-columns: 132px minmax(0, 1fr)
        grid-template-areas: '"rail main"'
        grid-gap: 8px
        padding: 8px 10px 10px 6px
        margin: 0
        height: 100vh
        mediaquery:
          "(max-width: 900px)":
            grid-template-columns: 100%
            grid-template-areas: |
              "rail"
              "main"
            height: auto
      cards:
{rail(active)}
        - type: vertical-stack
          view_layout:
            grid-area: main
          card_mod:
            style: |
              :host, #root {{
                background: {BG} !important;
                height: calc(100vh - 18px);
                overflow: auto;
              }}
          cards:
{header("My Home" if path == "home" else title)}
{body}
"""


HOME_BODY = f"""            - type: grid
              columns: 2
              square: false
              cards:
                - type: custom:mod-card
                  card_mod:
                    style: |
{CARD_SHELL}
                      ha-card {{
                        height: calc((100vh - 100px) * 0.44);
                        min-height: 0;
                      }}
                  card:
                    type: vertical-stack
                    cards:
                      - type: horizontal-stack
                        cards:
                          - type: custom:button-card
                            name: Lighting
                            icon: mdi:lightbulb
                            show_name: true
                            show_icon: true
                            tap_action:
                              action: navigate
                              navigation_path: /home-pro/lights
                            styles:
                              card:
                                - background: transparent
                                - box-shadow: none
                                - border: none
                                - height: 40px
                                - padding: 0
                              grid:
                                - grid-template-areas: '"i n"'
                                - grid-template-columns: 30px 1fr
                              icon:
                                - color: '#f5c542'
                                - width: 24px
                              name:
                                - color: '{TEXT}'
                                - font-size: 22px
                                - font-weight: '650'
                                - justify-self: start
                                - padding-left: 6px
                          - type: custom:button-card
                            name: All Off
                            show_icon: false
                            tap_action:
                              action: call-service
                              service: script.scene_all_off
                            styles:
                              card:
                                - background: transparent
                                - box-shadow: none
                                - border: none
                                - height: 40px
                              name:
                                - color: '{BLUE}'
                                - font-size: 15px
                                - font-weight: '600'
                                - justify-self: end
                      - type: custom:button-card
                        show_icon: false
                        show_name: false
                        tap_action:
                          action: none
                        styles:
                          card:
                            - background: transparent
                            - box-shadow: none
                            - border: none
                            - height: 4px
                      - type: horizontal-stack
                        cards:
{room_round("Living Room", "mdi:sofa-outline", ["light.living_room_ceiling", "light.living_room_lamp_left", "light.living_room_lamp_right"])}
{room_round("Bedroom", "mdi:bed-outline", ["light.bedroom_ceiling", "light.bedroom_bedside"])}
{room_round("Kitchen", "mdi:silverware-fork-knife", ["light.kitchen_overhead", "light.kitchen_undercabinet"])}
{room_round("Garage", "mdi:garage-variant", ["light.garage_overhead", "light.garage_exterior"])}
                - type: custom:mod-card
                  card_mod:
                    style: |
{CARD_SHELL}
                      ha-card {{
                        height: calc((100vh - 100px) * 0.44);
                        min-height: 0;
                      }}
                  card:
                    type: vertical-stack
                    cards:
                      - type: horizontal-stack
                        cards:
                          - type: custom:button-card
                            name: Security
                            icon: mdi:shield-check
                            show_name: true
                            show_icon: true
                            tap_action:
                              action: navigate
                              navigation_path: /home-pro/security
                            styles:
                              card:
                                - background: transparent
                                - box-shadow: none
                                - border: none
                                - height: 40px
                                - padding: 0
                              grid:
                                - grid-template-areas: '"i n"'
                                - grid-template-columns: 30px 1fr
                              icon:
                                - color: '{BLUE}'
                                - width: 24px
                              name:
                                - color: '{TEXT}'
                                - font-size: 22px
                                - font-weight: '650'
                                - justify-self: start
                                - padding-left: 6px
                          - type: custom:button-card
                            entity: alarm_control_panel.home_alarm
                            show_icon: true
                            show_name: true
                            icon: mdi:circle
                            name: |
                              [[[
                                const map = {{
                                  disarmed: 'Disarmed',
                                  armed_home: 'Armed Home',
                                  armed_away: 'Armed Away',
                                  armed_night: 'Armed Night',
                                  pending: 'Pending',
                                  triggered: 'Triggered',
                                  arming: 'Arming'
                                }};
                                return map[entity.state] || entity.state;
                              ]]]
                            tap_action:
                              action: navigate
                              navigation_path: /home-pro/security
                            styles:
                              card:
                                - background-color: |
                                    [[[
                                      if (entity.state === 'disarmed') return '#163d2a';
                                      if (entity.state === 'triggered') return '#5a1b1b';
                                      return '#5a3b12';
                                    ]]]
                                - border-radius: 999px
                                - box-shadow: none
                                - border: none
                                - height: 30px
                                - width: 128px
                                - padding: 0 10px
                                - margin-left: auto
                              grid:
                                - grid-template-areas: '"i n"'
                                - grid-template-columns: 12px 1fr
                              icon:
                                - width: 8px
                                - color: |
                                    [[[
                                      if (entity.state === 'disarmed') return '#4ade80';
                                      if (entity.state === 'triggered') return '#fca5a5';
                                      return '#fbbf24';
                                    ]]]
                              name:
                                - color: |
                                    [[[
                                      if (entity.state === 'disarmed') return '#86efac';
                                      if (entity.state === 'triggered') return '#fecaca';
                                      return '#fde68a';
                                    ]]]
                                - font-size: 13px
                                - font-weight: '650'
                      - type: horizontal-stack
                        cards:
{lock_tile("Front Door", "lock.front_door")}
{lock_tile("Back Door", "lock.back_door")}
                          - type: custom:button-card
                            name: Driveway
                            icon: mdi:chevron-right
                            show_icon: true
                            show_name: true
                            tap_action:
                              action: navigate
                              navigation_path: /home-pro/security
                            hold_action:
                              action: url
                              url_path: /local/demo-cameras/driveway-night.jpg
                            styles:
                              card:
                                - background-color: '{INNER}'
                                - background-image: url('/local/demo-cameras/driveway-night.jpg')
                                - background-size: cover
                                - background-position: center
                                - border-radius: 16px
                                - border: 1px solid #24344c
                                - box-shadow: none
                                - height: 100%
                                - min-height: 132px
                                - padding: 10px
                              grid:
                                - grid-template-areas: '"n i"'
                                - grid-template-columns: 1fr 18px
                              name:
                                - color: '#ffffff'
                                - font-size: 13px
                                - font-weight: '650'
                                - justify-self: start
                                - align-self: end
                                - text-shadow: 0 1px 4px #000
                              icon:
                                - color: '#ffffff'
                                - width: 18px
                                - align-self: end
            - type: grid
              columns: 2
              square: false
              cards:
                - type: custom:mod-card
                  card_mod:
                    style: |
{CARD_SHELL}
                      ha-card {{
                        height: calc((100vh - 100px) * 0.56);
                        min-height: 0;
                      }}
                  card:
                    type: vertical-stack
                    cards:
                      - type: horizontal-stack
                        cards:
                          - type: custom:button-card
                            name: Sonos
                            icon: mdi:music
                            show_name: true
                            show_icon: true
                            tap_action:
                              action: navigate
                              navigation_path: /home-pro/audio
                            styles:
                              card:
                                - background: transparent
                                - box-shadow: none
                                - border: none
                                - height: 40px
                                - padding: 0
                              grid:
                                - grid-template-areas: '"i n"'
                                - grid-template-columns: 30px 1fr
                              icon:
                                - color: '#c4b5fd'
                                - width: 24px
                              name:
                                - color: '{TEXT}'
                                - font-size: 22px
                                - font-weight: '650'
                                - justify-self: start
                                - padding-left: 6px
                          - type: custom:button-card
                            name: |
                              [[[
                                const grouped = states['input_boolean.sonos_group_kitchen']?.state === 'on'
                                  && states['input_boolean.sonos_group_bedroom']?.state === 'on';
                                return grouped ? 'Whole Home' : 'Living Room';
                              ]]]
                            icon: mdi:chevron-down
                            show_icon: true
                            triggers_update:
                              - input_boolean.sonos_group_kitchen
                              - input_boolean.sonos_group_bedroom
                            tap_action:
                              action: navigate
                              navigation_path: /home-pro/audio
                            styles:
                              card:
                                - background-color: '{INNER}'
                                - border-radius: 999px
                                - border: none
                                - box-shadow: none
                                - height: 30px
                                - width: 124px
                                - padding: 0 10px
                                - margin-left: auto
                              grid:
                                - grid-template-areas: '"n i"'
                                - grid-template-columns: 1fr 16px
                              name:
                                - color: '{TEXT}'
                                - font-size: 13px
                              icon:
                                - color: '{TEXT}'
                                - width: 16px
                      - type: horizontal-stack
                        cards:
                          - type: vertical-stack
                            cards:
                              - type: picture
                                image: /local/demo-cameras/album-art.jpg
                                tap_action:
                                  action: more-info
                                  entity: media_player.living_room
                                card_mod:
                                  style: |
                                    ha-card {{
                                      background: {INNER};
                                      border-radius: 14px;
                                      overflow: hidden;
                                      border: none;
                                      box-shadow: none;
                                      width: 104px;
                                      height: 104px;
                                    }}
                                    img {{
                                      width: 104px;
                                      height: 104px;
                                      object-fit: cover;
                                    }}
                              - type: markdown
                                content: >
                                  **{{{{ state_attr('media_player.living_room', 'media_title') or 'The Chain' }}}}**
                                  {{{{ state_attr('media_player.living_room', 'media_artist') or 'Fleetwood Mac' }}}}
                                card_mod:
                                  style: |
                                    ha-card {{
                                      background: transparent;
                                      box-shadow: none;
                                      border: none;
                                      color: {TEXT};
                                    }}
                                    ha-markdown {{
                                      padding: 6px 0 0 !important;
                                      color: {TEXT} !important;
                                    }}
                                    ha-markdown p {{
                                      margin: 0;
                                      color: {MUTED} !important;
                                      font-size: 13px;
                                    }}
                                    ha-markdown strong {{
                                      color: {TEXT} !important;
                                      font-size: 16px;
                                    }}
                              - type: horizontal-stack
                                cards:
                                  - type: custom:button-card
                                    icon: mdi:skip-previous
                                    show_name: false
                                    tap_action:
                                      action: call-service
                                      service: media_player.media_previous_track
                                      service_data:
                                        entity_id: media_player.living_room
                                    styles:
                                      card:
                                        - background: transparent
                                        - box-shadow: none
                                        - border: none
                                        - height: 42px
                                      icon:
                                        - color: '{TEXT}'
                                        - width: 22px
                                  - type: custom:button-card
                                    entity: media_player.living_room
                                    show_name: false
                                    icon: |
                                      [[[
                                        return entity.state === 'playing' ? 'mdi:pause' : 'mdi:play';
                                      ]]]
                                    tap_action:
                                      action: call-service
                                      service: media_player.media_play_pause
                                      service_data:
                                        entity_id: media_player.living_room
                                    styles:
                                      card:
                                        - background-color: '{ACTIVE}'
                                        - border-radius: 50%
                                        - box-shadow: none
                                        - border: none
                                        - width: 42px
                                        - height: 42px
                                        - margin: 0 auto
                                      icon:
                                        - color: '#ffffff'
                                        - width: 22px
                                  - type: custom:button-card
                                    icon: mdi:skip-next
                                    show_name: false
                                    tap_action:
                                      action: call-service
                                      service: media_player.media_next_track
                                      service_data:
                                        entity_id: media_player.living_room
                                    styles:
                                      card:
                                        - background: transparent
                                        - box-shadow: none
                                        - border: none
                                        - height: 42px
                                      icon:
                                        - color: '{TEXT}'
                                        - width: 22px
                          - type: vertical-stack
                            cards:
{volume_row("living_room", "Living Room")}
{volume_row("kitchen", "Kitchen")}
{volume_row("bedroom", "Bedroom")}
                - type: custom:mod-card
                  card_mod:
                    style: |
{CARD_SHELL}
                      ha-card {{
                        height: calc((100vh - 100px) * 0.56);
                        min-height: 0;
                      }}
                  card:
                    type: vertical-stack
                    cards:
                      - type: horizontal-stack
                        cards:
                          - type: custom:button-card
                            name: Network
                            icon: mdi:chart-bar
                            show_name: true
                            show_icon: true
                            tap_action:
                              action: navigate
                              navigation_path: /home-pro/network
                            styles:
                              card:
                                - background: transparent
                                - box-shadow: none
                                - border: none
                                - height: 40px
                                - padding: 0
                              grid:
                                - grid-template-areas: '"i n"'
                                - grid-template-columns: 30px 1fr
                              icon:
                                - color: '{BLUE}'
                                - width: 24px
                              name:
                                - color: '{TEXT}'
                                - font-size: 22px
                                - font-weight: '650'
                                - justify-self: start
                                - padding-left: 6px
                          - type: custom:button-card
                            entity: sensor.unifi_wan_status
                            show_icon: true
                            show_name: true
                            icon: mdi:circle
                            name: |
                              [[[
                                return entity.state === 'Connected' ? 'Online' : 'Offline';
                              ]]]
                            tap_action:
                              action: navigate
                              navigation_path: /home-pro/network
                            styles:
                              card:
                                - background-color: '#163d2a'
                                - border-radius: 999px
                                - box-shadow: none
                                - border: none
                                - height: 30px
                                - width: 104px
                                - padding: 0 10px
                                - margin-left: auto
                              grid:
                                - grid-template-areas: '"i n"'
                                - grid-template-columns: 12px 1fr
                              icon:
                                - width: 8px
                                - color: '#4ade80'
                              name:
                                - color: '#86efac'
                                - font-size: 13px
                                - font-weight: '650'
                      - type: horizontal-stack
                        cards:
                          - type: vertical-stack
                            cards:
                              - type: picture
                                image: /local/demo-cameras/gateway.png
                                tap_action:
                                  action: navigate
                                  navigation_path: /home-pro/network
                                card_mod:
                                  style: |
                                    ha-card {{
                                      background: transparent !important;
                                      border: none;
                                      box-shadow: none;
                                      width: 92px;
                                      margin: 8px auto 0;
                                    }}
                                    img {{
                                      width: 92px;
                                      height: 92px;
                                      object-fit: contain;
                                      background: transparent;
                                    }}
                              - type: markdown
                                content: >
                                  **{{{{ states('sensor.unifi_ap_online') }}}}/{{{{ states('sensor.unifi_ap_total') }}}}**
                                  Access Points
                                card_mod:
                                  style: |
                                    ha-card {{
                                      background: transparent;
                                      box-shadow: none;
                                      border: none;
                                      text-align: center;
                                    }}
                                    ha-markdown {{
                                      padding: 4px 0 0 !important;
                                      text-align: center;
                                    }}
                                    ha-markdown p {{
                                      margin: 0;
                                      color: {MUTED} !important;
                                      font-size: 12px;
                                    }}
                                    ha-markdown strong {{
                                      color: {TEXT} !important;
                                      font-size: 16px;
                                    }}
                          - type: vertical-stack
                            cards:
                              - type: custom:button-card
                                entity: sensor.unifi_wan_status
                                name: Internet
                                icon: mdi:web
                                show_state: true
                                state_display: |
                                  [[[
                                    return entity.state === 'Connected' ? 'Online' : entity.state;
                                  ]]]
                                tap_action:
                                  action: navigate
                                  navigation_path: /home-pro/network
                                styles:
                                  card:
                                    - background: transparent
                                    - box-shadow: none
                                    - border: none
                                    - padding: 10px 4px
                                  grid:
                                    - grid-template-areas: '"i n" "i s"'
                                    - grid-template-columns: 36px 1fr
                                  icon:
                                    - color: '{TEXT}'
                                    - width: 26px
                                  name:
                                    - color: '{MUTED}'
                                    - font-size: 13px
                                    - justify-self: start
                                  state:
                                    - color: '{TEXT}'
                                    - font-size: 16px
                                    - font-weight: '650'
                                    - justify-self: start
                              - type: custom:button-card
                                entity: sensor.unifi_clients_online
                                name: Clients
                                icon: mdi:lan
                                show_state: true
                                tap_action:
                                  action: navigate
                                  navigation_path: /home-pro/network
                                styles:
                                  card:
                                    - background: transparent
                                    - box-shadow: none
                                    - border: none
                                    - padding: 10px 4px
                                  grid:
                                    - grid-template-areas: '"i n" "i s"'
                                    - grid-template-columns: 36px 1fr
                                  icon:
                                    - color: '{TEXT}'
                                    - width: 26px
                                  name:
                                    - color: '{MUTED}'
                                    - font-size: 13px
                                    - justify-self: start
                                  state:
                                    - color: '{TEXT}'
                                    - font-size: 16px
                                    - font-weight: '650'
                                    - justify-self: start
"""


def light_card(entity: str, name: str) -> str:
    return f"""                - type: custom:mushroom-light-card
                  entity: {entity}
                  name: {name}
                  show_brightness_control: true
                  show_color_temp_control: true
                  use_light_color: true
                  collapsible_controls: false
                  card_mod:
                    style:
                      .: |
                        ha-card {{
                          background: {CARD};
                          border-radius: 18px;
                          border: 1px solid {BORDER};
                          box-shadow: none;
                          color: {TEXT};
                          --primary-text-color: {TEXT};
                          --secondary-text-color: {MUTED};
                        }}
                      mushroom-state-info$: |
                        .primary {{ color: {TEXT} !important; }}
                        .secondary {{ color: {MUTED} !important; }}
"""


def scene_btn(name: str, icon: str, script: str) -> str:
    return f"""                - type: custom:button-card
                  name: {name}
                  icon: {icon}
                  show_name: true
                  tap_action:
                    action: call-service
                    service: {script}
                  styles:
                    card:
                      - background-color: '{INNER}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 78px
                    icon:
                      - color: '{BLUE}'
                      - width: 24px
                    name:
                      - color: '{TEXT}'
                      - font-size: 13px
                      - margin-top: 6px
"""


LIGHTS_BODY = f"""            - type: markdown
              content: |
                ## Lighting
                {{{{ states('sensor.lights_on_count') }}}} lights on · Lutron-style dimming and color temperature
              card_mod:
                style: |
{INNER_CARD}
                  ha-markdown {{ color: {TEXT} !important; }}
                  ha-markdown h2, ha-markdown p {{ color: {TEXT} !important; }}
            - type: grid
              columns: 5
              square: false
              cards:
{scene_btn("Good Morning", "mdi:weather-sunset-up", "script.scene_good_morning")}
{scene_btn("Movie", "mdi:movie-open", "script.scene_movie")}
{scene_btn("Dinner", "mdi:silverware-fork-knife", "script.scene_dinner")}
{scene_btn("Away", "mdi:home-export-outline", "script.scene_away")}
{scene_btn("All Off", "mdi:lightbulb-off", "script.scene_all_off")}
            - type: grid
              columns: 3
              square: false
              cards:
{light_card("light.living_room_ceiling", "Living Ceiling")}
{light_card("light.living_room_lamp_left", "Living Lamp Left")}
{light_card("light.living_room_lamp_right", "Living Lamp Right")}
{light_card("light.kitchen_overhead", "Kitchen Overhead")}
{light_card("light.kitchen_undercabinet", "Kitchen Undercabinet")}
{light_card("light.bedroom_ceiling", "Bedroom Ceiling")}
{light_card("light.bedroom_bedside", "Bedroom Bedside")}
{light_card("light.garage_overhead", "Garage Overhead")}
{light_card("light.garage_exterior", "Garage Exterior")}
{light_card("light.exterior_porch", "Porch")}
{light_card("light.exterior_path", "Path Lights")}
"""


def zone_btn(name: str, entity: str, helper: str | None = None) -> str:
    tap = (
        f"""                  tap_action:
                    action: call-service
                    service: input_boolean.toggle
                    service_data:
                      entity_id: {helper}"""
        if helper
        else """                  tap_action:
                    action: more-info"""
    )
    return f"""                - type: custom:button-card
                  entity: {entity}
                  name: {name}
                  show_state: true
                  show_icon: true
                  show_name: true
{tap}
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 62px
                      - padding: 8px 12px
                    name:
                      - color: '{TEXT}'
                      - font-size: 14px
                      - justify-self: start
                      - align-self: end
                    state:
                      - color: '{MUTED}'
                      - font-size: 12px
                      - justify-self: start
                      - align-self: start
                    grid:
                      - grid-template-areas: '"i n" "i s"'
                      - grid-template-columns: 34px 1fr
                      - grid-template-rows: 1fr 1fr
                    icon:
                      - width: 22px
                      - justify-self: start
                      - color: |
                          [[[
                            return entity.state === 'on' || entity.state === 'unlocked' ? '#f0c56d' : '#e8eef8';
                          ]]]
"""


def camera_tile(label: str, image: str) -> str:
    return f"""                - type: custom:button-card
                  name: {label}
                  show_icon: false
                  show_name: true
                  tap_action:
                    action: url
                    url_path: /local/demo-cameras/{image}
                  hold_action:
                    action: url
                    url_path: /local/demo-cameras/{image}
                  styles:
                    card:
                      - background-image: url('/local/demo-cameras/{image}')
                      - background-size: cover
                      - background-position: center
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 118px
                    name:
                      - color: '#ffffff'
                      - font-size: 14px
                      - font-weight: '650'
                      - justify-self: start
                      - align-self: end
                      - padding: 10px
                      - text-shadow: 0 1px 4px #000
"""


SECURITY_BODY = f"""            - type: markdown
              content: |
                ## Security
                {{{{ states('sensor.house_secure_summary') }}}}
              card_mod:
                style: |
{INNER_CARD}
                  ha-markdown {{ color: {TEXT} !important; }}
                  ha-markdown h2, ha-markdown p {{ color: {TEXT} !important; }}
            - type: grid
              columns: 4
              square: false
              cards:
                - type: custom:button-card
                  entity: alarm_control_panel.home_alarm
                  name: Disarm
                  icon: mdi:shield-off-outline
                  tap_action:
                    action: call-service
                    service: alarm_control_panel.alarm_disarm
                    service_data:
                      entity_id: alarm_control_panel.home_alarm
                      code: "1234"
                  styles:
                    card:
                      - background-color: |
                          [[[
                            return entity.state === 'disarmed' ? '#163d2a' : '#162033';
                          ]]]
                      - border-radius: 16px
                      - border: none
                      - box-shadow: none
                      - height: 72px
                    icon:
                      - color: |
                          [[[
                            return entity.state === 'disarmed' ? '#86efac' : '#e8eef8';
                          ]]]
                    name:
                      - color: '#ffffff'
                - type: custom:button-card
                  name: Arm Stay
                  icon: mdi:shield-home
                  tap_action:
                    action: call-service
                    service: alarm_control_panel.alarm_arm_home
                    service_data:
                      entity_id: alarm_control_panel.home_alarm
                  styles:
                    card:
                      - background-color: '{INNER}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 72px
                    icon:
                      - color: '{BLUE}'
                    name:
                      - color: '{TEXT}'
                - type: custom:button-card
                  name: Arm Away
                  icon: mdi:shield-lock
                  tap_action:
                    action: call-service
                    service: alarm_control_panel.alarm_arm_away
                    service_data:
                      entity_id: alarm_control_panel.home_alarm
                  styles:
                    card:
                      - background-color: '{INNER}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 72px
                    icon:
                      - color: '#fbbf24'
                    name:
                      - color: '{TEXT}'
                - type: custom:button-card
                  name: Arm Night
                  icon: mdi:weather-night
                  tap_action:
                    action: call-service
                    service: alarm_control_panel.alarm_arm_night
                    service_data:
                      entity_id: alarm_control_panel.home_alarm
                  styles:
                    card:
                      - background-color: '{INNER}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 72px
                    icon:
                      - color: '#c4b5fd'
                    name:
                      - color: '{TEXT}'
            - type: grid
              columns: 2
              square: false
              cards:
{zone_btn("Front Door Lock", "lock.front_door")}
{zone_btn("Back Door Lock", "lock.back_door")}
{zone_btn("Front Door", "binary_sensor.front_door", "input_boolean.demo_front_door_open")}
{zone_btn("Back Door", "binary_sensor.back_door", "input_boolean.demo_back_door_open")}
{zone_btn("Living Window", "binary_sensor.living_window", "input_boolean.demo_living_window_open")}
{zone_btn("Garage Door", "binary_sensor.garage_door", "input_boolean.demo_garage_door_open")}
{zone_btn("Hall Motion", "binary_sensor.motion_hall", "input_boolean.demo_motion_hall")}
{zone_btn("Kitchen Smoke", "binary_sensor.smoke_kitchen", "input_boolean.demo_smoke_kitchen")}
{zone_btn("Water Leak", "binary_sensor.water_leak", "input_boolean.demo_water_leak")}
                - type: custom:button-card
                  entity: binary_sensor.house_perimeter_secure
                  name: Perimeter
                  icon: mdi:shield-home-outline
                  show_icon: true
                  show_state: true
                  state_display: |
                    [[[
                      return entity.state === 'on' ? 'Secure' : 'Open';
                    ]]]
                  tap_action:
                    action: more-info
                  styles:
                    card:
                      - background-color: '#10192b'
                      - border-radius: 16px
                      - border: 1px solid #1d2c44
                      - box-shadow: none
                      - height: 62px
                      - padding: 8px 12px
                    name:
                      - color: '#f4f7fb'
                      - font-size: 14px
                      - justify-self: start
                      - align-self: end
                    state:
                      - color: '#9aabc4'
                      - font-size: 12px
                      - justify-self: start
                      - align-self: start
                    grid:
                      - grid-template-areas: '"i n" "i s"'
                      - grid-template-columns: 34px 1fr
                      - grid-template-rows: 1fr 1fr
                    icon:
                      - width: 22px
                      - justify-self: start
                      - color: '#e8eef8'
            - type: markdown
              content: "## Cameras"
              card_mod:
                style: |
                  ha-card {{
                    background: transparent;
                    box-shadow: none;
                    border: none;
                  }}
                  ha-markdown h2 {{ color: {TEXT} !important; }}
            - type: grid
              columns: 4
              square: false
              cards:
{camera_tile("Front Door", "front_door.jpg")}
{camera_tile("Driveway", "driveway-night.jpg")}
{camera_tile("Back Yard", "back_yard.jpg")}
{camera_tile("Garage", "garage.jpg")}
"""


def media_card(entity: str, name: str) -> str:
    return f"""                - type: custom:mini-media-player
                  entity: {entity}
                  name: {name}
                  artwork: cover
                  source: icon
                  sound_mode: icon
                  group: true
                  hide:
                    power: true
                  card_mod:
                    style: |
                      ha-card {{
                        background: {CARD} !important;
                        border-radius: 18px;
                        border: 1px solid {BORDER};
                        box-shadow: none;
                        color: {TEXT} !important;
                        --primary-text-color: {TEXT};
                        --secondary-text-color: {MUTED};
                        --mini-media-player-base-color: {TEXT};
                        --mini-media-player-accent-color: {BLUE};
                        --mini-media-player-icon-color: {TEXT};
                        --mdc-theme-text-primary-on-background: {TEXT};
                      }}
                      .entity__info, .entity__info__media, .player__controls {{
                        color: {TEXT} !important;
                      }}
"""


AUDIO_BODY = f"""            - type: markdown
              content: |
                ## Sonos
                {{{{ state_attr('media_player.living_room', 'media_title') }}}} · {{{{ state_attr('media_player.living_room', 'media_artist') }}}} · {{{{ states('media_player.living_room') }}}}
              card_mod:
                style: |
{INNER_CARD}
                  ha-markdown {{ color: {TEXT} !important; }}
                  ha-markdown h2, ha-markdown p {{ color: {TEXT} !important; }}
            - type: grid
              columns: 4
              square: false
              cards:
{scene_btn("Whole Home", "mdi:speaker-multiple", "script.sonos_join_whole_home")}
{scene_btn("Ungroup", "mdi:speaker-off", "script.sonos_ungroup")}
{scene_btn("TV Audio", "mdi:television", "script.scene_movie")}
{scene_btn("All Off", "mdi:stop", "script.sonos_stop_all")}
            - type: grid
              columns: 3
              square: false
              cards:
{media_card("media_player.living_room", "Living Room")}
{media_card("media_player.kitchen", "Kitchen")}
{media_card("media_player.bedroom", "Bedroom")}
            - type: grid
              columns: 3
              square: false
              cards:
                - type: custom:button-card
                  entity: input_boolean.sonos_group_kitchen
                  name: Kitchen joined
                  icon: mdi:speaker
                  show_state: true
                  tap_action:
                    action: toggle
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 72px
                    name:
                      - color: '{TEXT}'
                    state:
                      - color: '{MUTED}'
                - type: custom:button-card
                  entity: input_boolean.sonos_group_bedroom
                  name: Bedroom joined
                  icon: mdi:speaker
                  show_state: true
                  tap_action:
                    action: toggle
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 72px
                    name:
                      - color: '{TEXT}'
                    state:
                      - color: '{MUTED}'
                - type: custom:button-card
                  entity: media_player.living_room
                  name: Living source
                  icon: mdi:spotify
                  show_state: true
                  tap_action:
                    action: more-info
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 72px
                    name:
                      - color: '{TEXT}'
                    state:
                      - color: '{MUTED}'
"""


def stat_card(entity: str, name: str, icon: str) -> str:
    return f"""                - type: custom:button-card
                  entity: {entity}
                  name: {name}
                  icon: {icon}
                  show_state: true
                  tap_action:
                    action: more-info
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 92px
                    icon:
                      - color: '{BLUE}'
                      - width: 24px
                    name:
                      - color: '{MUTED}'
                      - font-size: 13px
                    state:
                      - color: '{TEXT}'
                      - font-size: 18px
                      - font-weight: '650'
"""


NETWORK_BODY = f"""            - type: markdown
              content: |
                ## Network
                UniFi gateway, access points, clients, and guest Wi-Fi
              card_mod:
                style: |
{INNER_CARD}
                  ha-markdown {{ color: {TEXT} !important; }}
                  ha-markdown h2, ha-markdown p {{ color: {TEXT} !important; }}
            - type: grid
              columns: 4
              square: false
              cards:
{stat_card("sensor.unifi_wan_status", "Internet", "mdi:web")}
{stat_card("sensor.unifi_clients_online", "Clients", "mdi:lan")}
{stat_card("sensor.unifi_ap_online", "APs Online", "mdi:access-point")}
{stat_card("sensor.unifi_gateway_uptime", "Uptime", "mdi:timer-outline")}
{stat_card("sensor.unifi_wan_download", "Download", "mdi:download")}
{stat_card("sensor.unifi_wan_upload", "Upload", "mdi:upload")}
{stat_card("sensor.unifi_latency", "Latency", "mdi:speedometer")}
{stat_card("sensor.guest_wifi_status", "Guest Wi-Fi", "mdi:wifi")}
            - type: grid
              columns: 3
              square: false
              cards:
                - type: custom:button-card
                  name: Living Room AP
                  icon: mdi:access-point
                  show_label: true
                  label: Online · 11 clients
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 92px
                    icon:
                      - color: '{GREEN}'
                    name:
                      - color: '{TEXT}'
                    label:
                      - color: '{MUTED}'
                - type: custom:button-card
                  name: Kitchen AP
                  icon: mdi:access-point
                  show_label: true
                  label: Online · 7 clients
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 92px
                    icon:
                      - color: '{GREEN}'
                    name:
                      - color: '{TEXT}'
                    label:
                      - color: '{MUTED}'
                - type: custom:button-card
                  name: Garage AP
                  icon: mdi:access-point
                  show_label: true
                  label: Online · 6 clients
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 92px
                    icon:
                      - color: '{GREEN}'
                    name:
                      - color: '{TEXT}'
                    label:
                      - color: '{MUTED}'
            - type: grid
              columns: 2
              square: false
              cards:
                - type: custom:button-card
                  entity: input_boolean.guest_wifi
                  name: Guest Wi-Fi
                  icon: mdi:wifi
                  show_state: true
                  tap_action:
                    action: toggle
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 72px
                    name:
                      - color: '{TEXT}'
                    state:
                      - color: '{MUTED}'
                    icon:
                      - color: '{BLUE}'
                - type: custom:button-card
                  name: Simulate device join
                  icon: mdi:account-plus
                  tap_action:
                    action: call-service
                    service: script.simulate_device_join
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 72px
                    name:
                      - color: '{TEXT}'
                    icon:
                      - color: '{BLUE}'
"""


SETTINGS_BODY = f"""            - type: markdown
              content: |
                ## Settings
                Scenes, demo reset, and the integrations this panel is ready for.
              card_mod:
                style: |
{INNER_CARD}
                  ha-markdown {{ color: {TEXT} !important; }}
                  ha-markdown h2, ha-markdown p {{ color: {TEXT} !important; }}
            - type: grid
              columns: 4
              square: false
              cards:
                - type: custom:button-card
                  name: Lutron
                  icon: mdi:lightbulb-group
                  show_label: true
                  label: Lights and scenes
                  tap_action:
                    action: navigate
                    navigation_path: /home-pro/lights
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 96px
                    icon:
                      - color: '#f5c542'
                    name:
                      - color: '{TEXT}'
                    label:
                      - color: '{MUTED}'
                - type: custom:button-card
                  name: Alarm.com
                  icon: mdi:shield-home
                  show_label: true
                  label: Alarm, locks, cameras
                  tap_action:
                    action: navigate
                    navigation_path: /home-pro/security
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 96px
                    icon:
                      - color: '{BLUE}'
                    name:
                      - color: '{TEXT}'
                    label:
                      - color: '{MUTED}'
                - type: custom:button-card
                  name: Sonos
                  icon: mdi:speaker-multiple
                  show_label: true
                  label: Zones and grouping
                  tap_action:
                    action: navigate
                    navigation_path: /home-pro/audio
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 96px
                    icon:
                      - color: '#c4b5fd'
                    name:
                      - color: '{TEXT}'
                    label:
                      - color: '{MUTED}'
                - type: custom:button-card
                  name: UniFi
                  icon: mdi:access-point-network
                  show_label: true
                  label: WAN, APs, clients
                  tap_action:
                    action: navigate
                    navigation_path: /home-pro/network
                  styles:
                    card:
                      - background-color: '{CARD}'
                      - border-radius: 16px
                      - border: 1px solid {BORDER}
                      - box-shadow: none
                      - height: 96px
                    icon:
                      - color: '{BLUE}'
                    name:
                      - color: '{TEXT}'
                    label:
                      - color: '{MUTED}'
            - type: grid
              columns: 3
              square: false
              cards:
{scene_btn("Good Morning", "mdi:weather-sunset-up", "script.scene_good_morning")}
{scene_btn("Movie", "mdi:movie-open", "script.scene_movie")}
{scene_btn("Dinner", "mdi:silverware-fork-knife", "script.scene_dinner")}
{scene_btn("Away", "mdi:home-export-outline", "script.scene_away")}
{scene_btn("All Off", "mdi:lightbulb-off", "script.scene_all_off")}
{scene_btn("Demo Reset", "mdi:restore", "script.demo_reset")}
            - type: custom:mushroom-number-card
              entity: input_number.unifi_client_count
              name: UniFi Clients Online
              icon: mdi:lan
              display_mode: slider
              card_mod:
                style: |
                  ha-card {{
                    background: {CARD};
                    border-radius: 18px;
                    border: 1px solid {BORDER};
                    box-shadow: none;
                    color: {TEXT};
                    --primary-text-color: {TEXT};
                    --secondary-text-color: {MUTED};
                  }}
            - type: entities
              title: Pitch helpers
              show_header_toggle: false
              entities:
                - input_boolean.demo_front_door_open
                - input_boolean.demo_back_door_open
                - input_boolean.demo_garage_door_open
                - input_boolean.demo_living_window_open
                - input_boolean.demo_motion_hall
                - input_boolean.demo_smoke_kitchen
                - input_boolean.demo_water_leak
                - input_boolean.guest_wifi
                - script.simulate_device_join
                - script.simulate_door_open
              card_mod:
                style: |
                  ha-card {{
                    background: {CARD};
                    border-radius: 18px;
                    border: 1px solid {BORDER};
                    box-shadow: none;
                    color: {TEXT};
                    --primary-text-color: {TEXT};
                    --secondary-text-color: {MUTED};
                    --input-fill-color: #162033;
                    --mdc-text-field-fill-color: #162033;
                  }}
                  input, paper-input, ha-textfield, ha-input, ha-selector-number {{
                    background: #162033 !important;
                    color: #f4f7fb !important;
                    --mdc-text-field-fill-color: #162033;
                    --input-fill-color: #162033;
                  }}
"""


def main() -> None:
    yaml = f"""# =============================================================================
# Lovelace raw config — dark tablet Home panel matching the mock
# Import: Settings → Dashboards → Add dashboard → URL home-pro
# Then ⋮ → Raw configuration editor → paste this file → Save
# Requires: button-card, card-mod, layout-card, Mushroom, mini-media-player
# Optional: Kiosk Mode (hide_header / hide_sidebar)
# Images: /config/www/demo-cameras/
# =============================================================================

kiosk_mode:
  hide_header: true
  hide_sidebar: true

title: Home
views:
{view_shell("Home", "home", "mdi:home", HOME_BODY, "home")}
{view_shell("Lights", "lights", "mdi:lightbulb-outline", LIGHTS_BODY, "lights")}
{view_shell("Security", "security", "mdi:shield-check-outline", SECURITY_BODY, "security")}
{view_shell("Audio", "audio", "mdi:music", AUDIO_BODY, "audio")}
{view_shell("Network", "network", "mdi:chart-bar", NETWORK_BODY, "network")}
{view_shell("Settings", "settings", "mdi:cog-outline", SETTINGS_BODY, "settings")}
"""
    OUT.write_text(yaml)
    print(f"wrote {OUT} ({len(yaml.splitlines())} lines)")


if __name__ == "__main__":
    main()
