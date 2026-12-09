"""
IVT Provider Implementation
Provider for IVT heat pumps. Register lists differ per controller:
- rego600:  Rego 600/637 (providers/ivt/rego600, C00.pdf)
- rego1000: Rego 1000 / Bosch Pro Control 500 (providers/ivt/rego1000, C30.pdf)
"""

from pathlib import Path
from typing import Dict, Any, List, Optional

from providers.base import HeatPumpProvider
from . import rego600, rego1000

CONTROLLERS = {
    'rego600': rego600.CONTROLLER,
    'rego1000': rego1000.CONTROLLER,
}
DEFAULT_CONTROLLER = 'rego600'


class IVTProvider(HeatPumpProvider):
    """Provider implementation for IVT heat pumps"""

    def __init__(self, controller: Optional[str] = None):
        name = (controller or DEFAULT_CONTROLLER).lower().strip()
        if name not in CONTROLLERS:
            raise ValueError(
                f"Unsupported IVT controller: '{name}'. "
                f"Supported controllers: {', '.join(CONTROLLERS)}"
            )
        self._ctrl = CONTROLLERS[name]
        super().__init__(name)

    def get_brand_name(self) -> str:
        return "ivt"

    def get_display_name(self) -> str:
        return self._ctrl['display_name']

    def get_registers(self) -> Dict[str, Any]:
        return self._ctrl['registers']

    def get_alarm_codes(self) -> Dict[int, str]:
        return self._ctrl['alarm_codes']

    def get_alarm_register_id(self) -> str:
        return self._ctrl['alarm_register']

    def get_dashboard_title(self) -> str:
        return f"{self._ctrl['display_name']} Monitor"

    def get_runtime_register_ids(self) -> Dict[str, str]:
        """IVT Rego 600/637 splits runtime counters by heating and hot water; Rego 1000 has none"""
        return self._ctrl['runtime_registers']

    def get_energy_register_ids(self) -> Dict[str, str]:
        """Rego 1000 has energy counters split by heating and hot water"""
        return self._ctrl['energy_registers']

    def get_auxiliary_heat_config(self) -> Dict[str, Any]:
        return self._ctrl['aux_heat']

    def get_setpoint_pairs(self) -> List[Dict[str, str]]:
        return self._ctrl['setpoint_pairs']

    def get_metric_role_overrides(self) -> Dict[str, Optional[str]]:
        return self._ctrl['metric_roles']

    def get_regulation_line(self) -> Optional[Dict[str, Any]]:
        return self._ctrl['regulation']

    def alarm_code_is_active(self) -> bool:
        return self._ctrl['alarm_code_is_active']

    @classmethod
    def get_controllers(cls) -> Dict[str, str]:
        return {k: v['controller_name'] for k, v in CONTROLLERS.items()}

    def get_schema_path(self) -> Path:
        return Path(__file__).parent / self.controller / 'schema.yaml'

    def has_pump_speed_control(self) -> bool:
        return False

    def has_operating_mode(self) -> bool:
        return False

    def has_cooling(self) -> bool:
        return False

    def has_internal_heat_carrier_sensors(self) -> bool:
        return True

    def get_internal_heat_carrier_registers(self) -> Dict[str, str]:
        return {
            'heat_carrier_return': '0003',
            'heat_carrier_forward': '0004'
        }

    def has_dual_hot_water_sensors(self) -> bool:
        return len(self.get_hot_water_registers()) > 1

    def get_hot_water_registers(self) -> Dict[str, str]:
        return self._ctrl['hot_water_registers']

    def has_hot_gas_sensor(self) -> bool:
        return True

    def get_hot_gas_register(self) -> Optional[str]:
        return '000B'

    def has_holiday_mode(self) -> bool:
        return self.get_holiday_mode_register() is not None

    def get_holiday_mode_register(self) -> Optional[str]:
        return self._ctrl['holiday_register']

    def has_summer_mode(self) -> bool:
        return self.get_summer_mode_register() is not None

    def get_summer_mode_register(self) -> Optional[str]:
        return self._ctrl['summer_register']

    def has_extra_hot_water_mode(self) -> bool:
        return self.get_extra_hot_water_register() is not None

    def get_extra_hot_water_register(self) -> Optional[str]:
        return self._ctrl['extra_hot_water_register']

    def has_alarm_reset(self) -> bool:
        return self.get_alarm_reset_register() is not None

    def get_alarm_reset_register(self) -> Optional[str]:
        return self._ctrl['alarm_reset_register']

    def get_brand_specific_features(self) -> Dict[str, Any]:
        aux = self.get_auxiliary_heat_config()
        return {
            'controller': self.controller,
            'internal_heat_carrier': {
                'enabled': True,
                'registers': self.get_internal_heat_carrier_registers()
            },
            'dual_hot_water': {
                'enabled': self.has_dual_hot_water_sensors(),
                'registers': self.get_hot_water_registers()
            },
            'hot_gas_sensor': {
                'enabled': True,
                'register': self.get_hot_gas_register()
            },
            'auxiliary_heat_steps': {
                'enabled': aux['type'] == 'steps',
                'step1_register': aux.get('step1_register'),
                'step2_register': aux.get('step2_register'),
                'percentage_register': aux.get('percentage_register', aux.get('register'))
            },
            'runtime_split': {
                'enabled': bool(self.get_runtime_register_ids()),
                'description': 'Runtime counters split by heating/hotwater',
                'registers': self.get_runtime_register_ids()
            },
            'energy_split': {
                'enabled': bool(self.get_energy_register_ids()),
                'description': 'Energy counters split by heating/hotwater',
                'registers': self.get_energy_register_ids()
            },
            'heating_circuit_2': {
                'enabled': bool(self._ctrl['heating_circuit_2_registers']),
                'description': 'Second heating circuit [if installed]',
                'registers': self._ctrl['heating_circuit_2_registers']
            },
            'holiday_mode': {
                'enabled': self.has_holiday_mode(),
                'register': self.get_holiday_mode_register()
            },
            'summer_mode': {
                'enabled': self.has_summer_mode(),
                'register': self.get_summer_mode_register()
            },
            'extra_hot_water': {
                'enabled': self.has_extra_hot_water_mode(),
                'register': self.get_extra_hot_water_register()
            },
            'alarm_reset': {
                'enabled': self.has_alarm_reset(),
                'register': self.get_alarm_reset_register(),
                'description': 'Can reset alarms via register write'
            }
        }
