"""
IVT Rego 1000 Register Definitions
Based on Husdata H66 variable list for IVT Rego 1000 / Bosch Pro Control 500 (C30.pdf, 2025-11-14)
LW = Ground source Liquid/Water pump
AW pump = Air/Water pumps, EW pump = Exhaust Air pumps
"""

IVT_REGISTERS = {
    # Temperatures
    "0002": {
        "name": "radiator_forward",
        "label": "T1 Framledning",
        "unit": "°C",
        "type": "temperature",
        "description": "Water feed out to radiators"
    },
    "0003": {
        "name": "heat_carrier_return",
        "label": "T9 Värmebärare in",
        "unit": "°C",
        "type": "temperature",
        "description": "HP internal heat carrier return"
    },
    "0004": {
        "name": "heat_carrier_forward",
        "label": "T8 Värmebärare ut",
        "unit": "°C",
        "type": "temperature",
        "description": "HP internal heat supply forward"
    },
    "0005": {
        "name": "brine_in_evaporator",
        "label": "T10 Köldbärare in",
        "unit": "°C",
        "type": "temperature",
        "description": "Supply in from ground source for LW pumps, Evaporator for AW & EW pumps"
    },
    "0006": {
        "name": "brine_out_condenser",
        "label": "T11 Köldbärare ut",
        "unit": "°C",
        "type": "temperature",
        "description": "Supply out to ground source for LW pumps, Condenser for AW & EW pumps"
    },
    "0007": {
        "name": "outdoor_temp",
        "label": "T2 Ute",
        "unit": "°C",
        "type": "temperature",
        "description": "Outdoor sensor"
    },
    "0008": {
        "name": "indoor_temp",
        "label": "T5 Rum",
        "unit": "°C",
        "type": "temperature",
        "description": "Indoor sensor [if installed]"
    },
    "0009": {
        "name": "hot_water_top",
        "label": "T3 Varmvatten",
        "unit": "°C",
        "type": "temperature",
        "description": "Warm water tank temp"
    },
    "000B": {
        "name": "hot_gas_compressor",
        "label": "T6 Hetgas",
        "unit": "°C",
        "type": "temperature",
        "description": "Hot gas from compressor before expansion valve"
    },
    "000E": {
        "name": "air_intake",
        "unit": "°C",
        "type": "temperature",
        "description": "Air intake for AW/EW pumps"
    },
    "0011": {
        "name": "pool_temp",
        "unit": "°C",
        "type": "temperature",
        "description": "Pool temp [if installed]"
    },
    "0020": {
        "name": "radiator_forward_2",
        "label": "E12.T1 Framledning krets 2",
        "unit": "°C",
        "type": "temperature",
        "description": "Feed to radiators for heat circuit 2 [if installed]"
    },
    "0021": {
        "name": "indoor_temp_2",
        "label": "E12.T5 Rum krets 2",
        "unit": "°C",
        "type": "temperature",
        "description": "Indoor sensor for circuit 2 [if installed]"
    },

    # Status
    "1A01": {
        "name": "compressor_status",
        "unit": "",
        "type": "status",
        "description": "0=Off, 1=On"
    },
    "1A04": {
        "name": "brine_pump_status",
        "unit": "",
        "type": "status",
        "description": "Ground source pump. 0=Off, 1=On (LW pumps only)"
    },
    "1A05": {
        "name": "pump_heat_circuit",
        "unit": "",
        "type": "status",
        "description": "Internal circulation pump. 0=Off, 1=On"
    },
    "1A06": {
        "name": "radiator_pump_status",
        "unit": "",
        "type": "status",
        "description": "Radiator pump. 0=Off, 1=On"
    },
    "1A07": {
        "name": "switch_valve_status",
        "unit": "",
        "type": "status",
        "description": "Switch valve position 0=Radiator heating, 1=Hot Water heating"
    },
    "1A08": {
        "name": "switch_valve_2_status",
        "unit": "",
        "type": "status",
        "description": "Switch valve position 0=Radiator heating, 1=Hot Water heating for HC2 [if installed]"
    },
    "1A09": {
        "name": "fan_status",
        "unit": "",
        "type": "status",
        "description": "Status of fan for AW/EW pumps"
    },
    "1A0A": {
        "name": "high_pressostat",
        "unit": "",
        "type": "status",
        "description": "Status of high pressostat"
    },
    "1A0B": {
        "name": "low_pressostat",
        "unit": "",
        "type": "status",
        "description": "Status of low pressostat"
    },
    "1A0C": {
        "name": "heating_cable",
        "unit": "",
        "type": "status",
        "description": "Heating cable for outdoor unit, AW pumps only. 0=Off, 1=On"
    },
    "1A0D": {
        "name": "crank_case_heater",
        "unit": "",
        "type": "status",
        "description": "Heating cable for outdoor unit crank case, AW pumps only. 0=Off, 1=On"
    },
    "1A21": {
        "name": "radiator_pump_2_status",
        "unit": "",
        "type": "status",
        "description": "Radiator pump HC2. 0=Off, 1=On [if installed]"
    },

    # Alarm
    "1A20": {
        "name": "alarm_status",
        "unit": "",
        "type": "alarm",
        "description": "Pump alarm. >0 = Alarming"
    },

    # Additional heat
    "3104": {
        "name": "additional_heat_percent",
        "unit": "%",
        "type": "percentage",
        "description": "Applied additional electrical heater to support compressor. Commonly 9kW max."
    },

    # Setpoints
    "0111": {
        "name": "warm_water_setpoint",
        "label": "T3 Varmvatten börvärde",
        "unit": "°C",
        "type": "temperature",
        "description": "Target temp for warm tap water"
    },
    "0107": {
        "name": "heating_setpoint",
        "label": "T1 Framledning börvärde",
        "unit": "°C",
        "type": "temperature",
        "description": "Target temp for heating circuit 1"
    },
    "0120": {
        "name": "heating_setpoint_2",
        "label": "E12.T1 Framledning börvärde krets 2",
        "unit": "°C",
        "type": "temperature",
        "description": "Target temp for heating circuit 2"
    },
    "0203": {
        "name": "room_temp_setpoint",
        "label": "T5 Rum börvärde",
        "unit": "°C",
        "type": "temperature",
        "description": "Set room temp if indoor sensor is installed (M1.1.11.3)"
    },
    "0220": {
        "name": "room_temp_setpoint_2",
        "label": "E12.T5 Rum börvärde krets 2",
        "unit": "°C",
        "type": "temperature",
        "description": "Set room temp for circuit 2 if indoor sensor panel is installed"
    },
    "0219": {
        "name": "pool_temp_setpoint",
        "unit": "°C",
        "type": "temperature",
        "description": "Set pool temp [if installed]"
    },

    # Settings (read/write in H66)
    "2204": {
        "name": "room_sensor_influence",
        "unit": "°C",
        "type": "number",
        "description": "How much room temp should influence heating (if indoor sensor installed) (M1.1.10.1)"
    },
    "0205": {
        "name": "heat_curve_left",
        "unit": "°C",
        "type": "temperature",
        "description": "Heat circuit 1 curve, left most point (M1.1.5)"
    },
    "0206": {
        "name": "heat_curve_right",
        "unit": "°C",
        "type": "temperature",
        "description": "Heat circuit 1 curve, right most point (M1.1.5)"
    },
    "0222": {
        "name": "heat_curve_left_2",
        "unit": "°C",
        "type": "temperature",
        "description": "Heat circuit 2 curve, left most point [if installed]"
    },
    "0223": {
        "name": "heat_curve_right_2",
        "unit": "°C",
        "type": "temperature",
        "description": "Heat circuit 2 curve, right most point [if installed]"
    },
    "0217": {
        "name": "outdoor_temp_offset",
        "unit": "°C",
        "type": "temperature",
        "description": "Positive or negative offset applied to the outdoor temp sensor value"
    },
    "6209": {
        "name": "extra_warm_water_hours",
        "unit": "hours",
        "type": "setting",
        "description": "Hours the extra warm water function is active (M2.3)"
    },
    "1210": {
        "name": "holiday_mode",
        "unit": "",
        "type": "setting",
        "description": "1=Holiday on, 0=Holiday off (M3.1.1)"
    },
    "B20A": {
        "name": "summer_mode",
        "unit": "",
        "type": "number",
        "description": "0=Summer mode off (winter mode on), 1=Auto, 2=Summer mode on (M1.10.1.1)"
    },
    "2213": {
        "name": "warm_water_program",
        "unit": "",
        "type": "number",
        "description": "Warm water program. 0=Comfort, 1=Economy (M2.2)"
    },
    "2216": {
        "name": "warm_water_state",
        "unit": "",
        "type": "number",
        "description": "Warm water mode for Rego 3.7.0 and later. 0=Comfort, 1=Economy, 2=Super Saver"
    },
    "221C": {
        "name": "warm_water_time_program",
        "unit": "",
        "type": "number",
        "description": "Warm water scheduler. 0=Always make WW, 1=Program 1, 2=Program 2 (M2.5.1)"
    },
    "2233": {
        "name": "external_control",
        "unit": "",
        "type": "number",
        "description": "External control input 1 blocks heat pump operation. 1=Activated, 0=Inactivated (Rego 1.12.1+)"
    },
    "2234": {
        "name": "external_control_2",
        "unit": "",
        "type": "number",
        "description": "External control input 2 blocks heat pump operation. 1=Activated, 0=Inactivated (Rego 1.12.1+)"
    },
    "02F1": {
        "name": "room_controller_temp",
        "unit": "°C",
        "type": "temperature",
        "description": "Emulated indoor temp when room controller emulation is enabled in H66"
    },
    "22F3": {
        "name": "room_ctrl_dial_range",
        "unit": "",
        "type": "number",
        "description": "Offset against target room temp. 6=3 degrees offset, 0=no offset (room controller emulation)"
    },

    # Custom registers added in H66 (Home > Add custom register, not Writable).
    # The 0Dxx/2Dxx slot depends on the order they were added. Variable numbers from
    # esphome-rego1000 v3.14, verified on Rego 3.15.0.
    "0D02": {
        "name": "heating_target",
        "label": "Börvärde värme",
        "unit": "°C",
        "type": "temperature",
        "description": "Custom register 3387 (HEATING_SETPOINT): calculated heating setpoint"
    },
    "0D03": {
        "name": "heating_stop_temp",
        "label": "Stopptemp värme",
        "unit": "°C",
        "type": "temperature",
        "description": "Custom register 338E (HEATING_STOP): temp where heating stops"
    },
    "2D01": {
        "name": "aux_start_timer",
        "label": "Tid till tillsats",
        "unit": "",
        "type": "number",
        "description": "Custom register 3ABA (TILLSKOTT_START_TIMER): countdown before additional heat may start, unit unverified"
    },

    # Energy counters (Husdata type 5 = kWh, raw value x10)
    "5C52": {
        "name": "supp_energy_heating",
        "unit": "kWh",
        "type": "energy_counter",
        "description": "Energy consumed for heating"
    },
    "5C53": {
        "name": "supp_energy_hotwater",
        "unit": "kWh",
        "type": "energy_counter",
        "description": "Energy consumed for hot water production"
    },
    "5C55": {
        "name": "compressor_energy_heating",
        "unit": "kWh",
        "type": "energy_counter",
        "description": "Compressor consumption for heating"
    },
    "5C56": {
        "name": "compressor_energy_hotwater",
        "unit": "kWh",
        "type": "energy_counter",
        "description": "Compressor consumption for hot water production"
    },
    "5C58": {
        "name": "aux_energy_heating",
        "unit": "kWh",
        "type": "energy_counter",
        "description": "Electrical additional heater consumption for heating"
    },
    "5C59": {
        "name": "aux_energy_hotwater",
        "unit": "kWh",
        "type": "energy_counter",
        "description": "Electrical additional heater consumption for hot water production"
    },

    # Controller version
    "2F00": {
        "name": "prog_ver_major",
        "unit": "",
        "type": "version",
        "description": "Controller version, major"
    },
    "2F01": {
        "name": "prog_ver_minor",
        "unit": "",
        "type": "version",
        "description": "Controller version, minor"
    },
    "2F02": {
        "name": "prog_ver_revision",
        "unit": "",
        "type": "version",
        "description": "Controller version, revision"
    },

    # Power & Energy (common H60/H66 registers, not in C30.pdf)
    "CFAA": {
        "name": "power_consumption",
        "unit": "W",
        "type": "power",
        "description": "Real-time power consumption in Watts"
    },
    "5FAB": {
        "name": "accumulated_energy",
        "unit": "kWh",
        "type": "energy",
        "description": "Total accumulated energy consumption"
    },
}
