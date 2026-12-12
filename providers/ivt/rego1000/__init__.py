"""IVT Rego 1000 / Bosch Pro Control 500 controller (Husdata C30.pdf)"""

from .registers import IVT_REGISTERS
from .alarms import IVT_ALARM_CODES

CONTROLLER = {
    'display_name': 'IVT Rego 1000',
    'controller_name': 'Rego 1000',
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
    'metric_roles': {
        'hot_gas': 'hot_gas_compressor',
        'radiator_return': 'heat_carrier_return',  # No radiator return sensor, T9 is the closest
        'alarm_code': None,
        'internal_pump': 'pump_heat_circuit',
    },
    'alarm_code_is_active': True,
    # Rego 1000 regulates on the flow temperature T1. The stop temp comes from H66 custom register 338E;
    # without it (or with the compressor off, no start temp register) T1 is shown against its setpoint.
    'regulation': {
        'stop': 'heating_stop_temp',
        'setpoint': 'heating_setpoint',
        'actual': 'radiator_forward',
        'label': 'T1',
        'hot_water_setpoint': 'warm_water_setpoint',
        'hot_water_actual': 'hot_water_top',
    },
    # Rego 1000 regulates heating on the flow temperature (T1)
    'setpoint_pairs': [
        {'name': 'Värme', 'setpoint': 'heating_setpoint', 'actual': 'radiator_forward'},
        {'name': 'Varmvatten', 'setpoint': 'warm_water_setpoint', 'actual': 'hot_water_top'},
        {'name': 'Rum', 'setpoint': 'room_temp_setpoint', 'actual': 'indoor_temp'},
        # Circuit 2 is rarely used: hidden in the chart legend by default
        {'name': 'Värme krets 2', 'setpoint': 'heating_setpoint_2', 'actual': 'radiator_forward_2', 'hidden': True},
        {'name': 'Rum krets 2', 'setpoint': 'room_temp_setpoint_2', 'actual': 'indoor_temp_2', 'hidden': True},
    ],
}
