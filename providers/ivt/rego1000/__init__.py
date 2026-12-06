"""IVT Rego 1000 / Bosch Pro Control 500 controller (Husdata C30.pdf)"""

from .registers import IVT_REGISTERS
from .alarms import IVT_ALARM_CODES

CONTROLLER = {
    'display_name': 'IVT Rego 1000',
    'registers': IVT_REGISTERS,
    'alarm_codes': IVT_ALARM_CODES,
    # No alarm code register, only alarm status
    'alarm_register': '1A20',
    'runtime_registers': {},
    'energy_registers': {
        'supp_heating': '5C52',
        'supp_hotwater': '5C53',
        'compressor_heating': '5C55',
        'compressor_hotwater': '5C56',
        'aux_heating': '5C58',
        'aux_hotwater': '5C59'
    },
    'aux_heat': {
        'type': 'percentage',
        'register': '3104',
        'max_power_kw': 9,
        'description': 'Auxiliary electrical heater'
    },
    'hot_water_registers': {
        'hot_water_top': '0009'
    },
    'holiday_register': '1210',
    'summer_register': 'B20A',
    'extra_hot_water_register': '6209',
    'alarm_reset_register': None,
    'heating_circuit_2_registers': {
        'radiator_forward_2': '0020',
        'indoor_temp_2': '0021',
        'heating_setpoint_2': '0120',
        'radiator_pump_2_status': '1A21',
        'switch_valve_2_status': '1A08'
    },
}
