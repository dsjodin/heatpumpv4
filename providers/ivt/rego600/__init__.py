"""IVT Rego 600/637 controller (Husdata C00.pdf)"""

from .registers import IVT_REGISTERS
from .alarms import IVT_ALARM_CODES

CONTROLLER = {
    'display_name': 'IVT Greenline',
    'controller_name': 'Rego 600/637',
    'registers': IVT_REGISTERS,
    'alarm_codes': IVT_ALARM_CODES,
    'alarm_register': 'BA91',
    'runtime_registers': {
        'compressor_heating': '6C55',
        'compressor_hotwater': '6C56',
        'aux_heating': '6C58',
        'aux_hotwater': '6C59'
    },
    'energy_registers': {},
    'aux_heat': {
        'type': 'steps',
        'percentage_register': '3104',
        'step1_register': '1A02',
        'step1_power_kw': 3,
        'step2_register': '1A03',
        'step2_power_kw': 6,
        'max_power_kw': 9,
        'description': 'Auxiliary electrical heater with 2 steps (3kW + 6kW)'
    },
    'hot_water_registers': {
        'hot_water_top': '0009',     # Internal tank
        'warm_water_2_mid': '000A'   # External tank (if installed)
    },
    'holiday_register': '2210',
    'summer_register': '020A',
    'extra_hot_water_register': '7209',
    'alarm_reset_register': '12F2',
    'heating_circuit_2_registers': {},
    'metric_roles': {
        'hot_gas': 'hot_gas_compressor',
        'internal_pump': 'pump_heat_circuit',
    },
    # Rego 600 info screen: compressor stops at GT1 setpoint + switch diff/2 (menu 1.4, factory 5 C).
    # The diff is not readable via H66; config.yaml operation.heating_switch_diff overrides it.
    'regulation': {
        'type': 'stop_temp',
        'setpoint': 'heating_setpoint',
        'actual': 'radiator_return',
        'label': 'Rad',
        'switch_diff': 5.0,
        'hot_water_stop': 'warm_water_stop_temp',
        'hot_water_actual': 'hot_water_top',
    },
    # BA91 is the last triggered alarm and keeps its value after reset; 1A20 is the active alarm
    'alarm_code_is_active': False,
    # Rego 600 regulates heating on the radiator return (GT1)
    'setpoint_pairs': [
        {'name': 'Värme', 'setpoint': 'heating_setpoint', 'actual': 'radiator_return'},
        {'name': 'Varmvatten', 'setpoint': 'warm_water_setpoint', 'actual': 'hot_water_top'},
        {'name': 'Rum', 'setpoint': 'room_temp_setpoint', 'actual': 'indoor_temp'},
    ],
}
