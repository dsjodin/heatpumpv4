"""
IVT Rego 1000 Provider Implementation
Provider for IVT heat pumps with Rego 1000 controller (also Bosch Pro Control 500)
"""

from typing import Dict, Any, Optional

from providers.base import HeatPumpProvider
from .registers import IVT_REGO1000_REGISTERS
from .alarms import IVT_REGO1000_ALARM_CODES


class IVTRego1000Provider(HeatPumpProvider):
    """Provider implementation for IVT heat pumps with Rego 1000"""

    def get_brand_name(self) -> str:
        return "ivt_rego1000"

    def get_display_name(self) -> str:
        return "IVT Rego 1000"

    def get_registers(self) -> Dict[str, Any]:
        return IVT_REGO1000_REGISTERS

    def get_alarm_codes(self) -> Dict[int, str]:
        return IVT_REGO1000_ALARM_CODES

    def get_alarm_register_id(self) -> str:
        # Rego 1000 has no alarm code register, only alarm status
        return "1A20"

    def get_dashboard_title(self) -> str:
        return "IVT Rego 1000 Monitor"

    def get_runtime_register_ids(self) -> Dict[str, str]:
        # No runtime counters in the Rego 1000 list
        return {}

    def get_energy_register_ids(self) -> Dict[str, str]:
        return {
            'supp_heating': '5C52',
            'supp_hotwater': '5C53',
            'compressor_heating': '5C55',
            'compressor_hotwater': '5C56',
            'aux_heating': '5C58',
            'aux_hotwater': '5C59'
        }

    def get_auxiliary_heat_config(self) -> Dict[str, Any]:
        return {
            'type': 'percentage',
            'register': '3104',
            'max_power_kw': 9,
            'description': 'Auxiliary electrical heater'
        }

    def has_internal_heat_carrier_sensors(self) -> bool:
        return True

    def get_internal_heat_carrier_registers(self) -> Dict[str, str]:
        return {
            'heat_carrier_return': '0003',
            'heat_carrier_forward': '0004'
        }

    def has_hot_gas_sensor(self) -> bool:
        return True

    def get_hot_gas_register(self) -> Optional[str]:
        return '000B'

    def has_holiday_mode(self) -> bool:
        return True

    def get_holiday_mode_register(self) -> Optional[str]:
        return '1210'

    def has_summer_mode(self) -> bool:
        return True

    def get_summer_mode_register(self) -> Optional[str]:
        return 'B20A'

    def has_extra_hot_water_mode(self) -> bool:
        return True

    def get_extra_hot_water_register(self) -> Optional[str]:
        return '6209'

    def get_brand_specific_features(self) -> Dict[str, Any]:
        return {
            'internal_heat_carrier': {
                'enabled': True,
                'registers': self.get_internal_heat_carrier_registers()
            },
            'hot_gas_sensor': {
                'enabled': True,
                'register': self.get_hot_gas_register()
            },
            'energy_split': {
                'enabled': True,
                'description': 'Energy counters split by heating/hotwater',
                'registers': self.get_energy_register_ids()
            },
            'holiday_mode': {
                'enabled': True,
                'register': self.get_holiday_mode_register()
            },
            'summer_mode': {
                'enabled': True,
                'register': self.get_summer_mode_register()
            },
            'extra_hot_water': {
                'enabled': True,
                'register': self.get_extra_hot_water_register()
            },
            'heating_circuit_2': {
                'enabled': True,
                'description': 'Second heating circuit [if installed]',
                'registers': {
                    'radiator_forward_2': '0020',
                    'indoor_temp_2': '0021',
                    'heating_setpoint_2': '0120',
                    'radiator_pump_2_status': '1A21',
                    'switch_valve_2_status': '1A08'
                }
            }
        }
